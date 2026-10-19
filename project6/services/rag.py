import csv
import json
import os
import tempfile
from typing import List, Tuple

import numpy as np
import tiktoken as tkn
from pdf2image import convert_from_path
from PyPDF2 import PdfReader

# Global configuration
CSV_FILE_PATH = "data/ThePragmaticProgrammer.embeddings.csv"
PDF_FILE_PATH = "data/ThePragmaticProgrammer.pdf"
LOCAL_EMBEDDING_MODEL = "all-mpnet-base-v2"
_embedding_generator = None


async def ask_book(query: str, return_image: bool = False):
    """Answer a question using retrieved passages from The Pragmatic Programmer.

    The page number is the one-based page number in the supplied PDF.
    """
    from services import llm

    document_name = os.path.basename(PDF_FILE_PATH)
    records = []
    if os.path.isfile(CSV_FILE_PATH):
        records = load_embeddings_from_csv(CSV_FILE_PATH)
        records = [row for row in records if row["document_name"] == document_name]

    if not records:
        pages = __extract_text_from_pdf(PDF_FILE_PATH)
        # MPNet's default input limit is 384 tokens; shorter retrieval chunks avoid
        # silently dropping the tail of a 1500-token page chunk during embedding.
        chunks = await __chunk_prompt(pages, chunk_size=350, overlap=50)
        if not chunks:
            raise ValueError(f"No text could be extracted from {PDF_FILE_PATH}")
        embeddings = await __calculate_embeddings([text for _, text in chunks])
        save_embeddings_to_csv(
            CSV_FILE_PATH,
            document_name,
            [page for page, _ in chunks],
            embeddings,
            [text for _, text in chunks],
        )
        records = load_embeddings_from_csv(CSV_FILE_PATH)

    # LocalEmbeddingGenerator normalizes its vectors, so dot product is cosine similarity.
    query_embedding = (await __calculate_embeddings([query]))[0]
    matrix = np.asarray([row["embedding"] for row in records], dtype=np.float32)
    if matrix.ndim != 2 or matrix.shape[1] != len(query_embedding):
        raise ValueError("Cached embeddings do not match the active embedding model")
    similarities = matrix @ np.asarray(query_embedding, dtype=np.float32)
    top_indices = np.argsort(similarities)[::-1][:3]
    retrieved = [records[int(index)] for index in top_indices]
    best = retrieved[0]

    context = "\n\n".join(
        f"[PDF page {row['page_number']}]\n{row['context']}" for row in retrieved
    )
    prompt = (
        "Answer the user's question using the book excerpts below as evidence. "
        "Do not invent details that the excerpts do not support. Explain the relevant "
        "ideas clearly and mention the PDF page number(s) that support the answer.\n\n"
        f"Book excerpts:\n{context}\n\nUser question: {query}"
    )
    answer, _ = llm.converse_sync(prompt=prompt, messages=[])

    image_data = None
    if return_image:
        try:
            image_data = __extract_page_as_image(PDF_FILE_PATH, best["page_number"])
        except Exception:
            # The text answer and page reference remain useful when rendering is unavailable.
            image_data = None

    return {
        "answer": answer,
        "page_number": best["page_number"],
        "context": best["context"],
        "image_data": image_data,
    }


def __extract_text_from_pdf(pdf_path: str) -> List[Tuple[int, str]]:
    """Extract text from each PDF page as (one-based page number, text)."""
    reader = PdfReader(pdf_path)
    return [
        (page_number, page.extract_text() or "")
        for page_number, page in enumerate(reader.pages, start=1)
    ]


def __extract_page_as_image(pdf_path: str, page_number: int) -> bytes:
    """Render a one-based PDF page number to PNG bytes."""
    if page_number < 1:
        raise ValueError("page_number must be a one-based positive integer")
    images = convert_from_path(
        pdf_path,
        first_page=page_number,
        last_page=page_number,
        fmt="png",
        single_file=True,
    )
    if not images:
        raise ValueError(f"Could not render PDF page {page_number}")
    image_bytes = __import__("io").BytesIO()
    images[0].save(image_bytes, format="PNG")
    return image_bytes.getvalue()


async def __chunk_prompt(
    pages_text: List[Tuple[int, str]], chunk_size: int = 1500, overlap: int = 50
) -> List[Tuple[int, str]]:
    """Split page text into overlapping token chunks while preserving page numbers."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")

    encoding = tkn.get_encoding("cl100k_base")
    chunks: List[Tuple[int, str]] = []
    step = chunk_size - overlap
    for page_number, text in pages_text:
        if not text or not text.strip():
            continue
        tokens = encoding.encode(text)
        if len(tokens) <= chunk_size:
            chunks.append((page_number, text.strip()))
            continue
        for start in range(0, len(tokens), step):
            piece = tokens[start : start + chunk_size]
            if not piece:
                break
            chunk_text = encoding.decode(piece).strip()
            if chunk_text:
                chunks.append((page_number, chunk_text))
            if start + chunk_size >= len(tokens):
                break
    return chunks


class LocalEmbeddingGenerator:
    """Local sentence-transformer embedding generator."""

    def __init__(self, model_name: str = LOCAL_EMBEDDING_MODEL):
        self.model_name = model_name
        self._model = None
        self._dimension = None

    def _load_model(self):
        if self._model is None:
            try:
                os.environ.setdefault(
                    "HF_HOME", os.path.abspath(os.path.join(".cache", "huggingface"))
                )
                from sentence_transformers import SentenceTransformer

                print(f"Loading local embedding model: {self.model_name}")
                self._model = SentenceTransformer(self.model_name, device="cpu")
                test_embedding = self._model.encode(["test"], normalize_embeddings=True)
                self._dimension = test_embedding.shape[1]
                print(f"Local embedding model loaded. Dimension: {self._dimension}")
            except ImportError as exc:
                raise ImportError(
                    "sentence-transformers is required for local embeddings. "
                    "Install it with: pip install sentence-transformers"
                ) from exc
            except Exception as exc:
                raise RuntimeError(
                    f"Failed to load local embedding model {self.model_name}: {exc}"
                ) from exc

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        self._load_model()
        embeddings = self._model.encode(
            texts, batch_size=32, normalize_embeddings=True, show_progress_bar=False
        )
        return embeddings.tolist()

    def generate_single_embedding(self, text: str) -> List[float]:
        return self.generate_embeddings([text])[0]

    @property
    def embedding_dimension(self) -> int:
        if self._dimension is None:
            self._load_model()
        return self._dimension


def _get_embedding_generator() -> LocalEmbeddingGenerator:
    global _embedding_generator
    if _embedding_generator is None:
        _embedding_generator = LocalEmbeddingGenerator()
    return _embedding_generator


async def __calculate_embeddings(
    documents: List[str], batch_size: int = 20
) -> List[List[float]]:
    """Generate normalized embeddings in batches using the local model."""
    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")
    if not documents:
        return []

    generator = _get_embedding_generator()
    embeddings: List[List[float]] = []
    for start in range(0, len(documents), batch_size):
        embeddings.extend(generator.generate_embeddings(documents[start : start + batch_size]))
    return embeddings


def save_embeddings_to_csv(
    file_path: str,
    document_name: str,
    page_numbers: List[int],
    embeddings: List[List[float]],
    contexts: List[str],
):
    """Atomically cache document metadata, page numbers, vectors, and contexts as CSV."""
    if not (len(page_numbers) == len(embeddings) == len(contexts)):
        raise ValueError("page_numbers, embeddings, and contexts must have equal lengths")

    directory = os.path.dirname(os.path.abspath(file_path))
    os.makedirs(directory, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", dir=directory, delete=False
        ) as temp_file:
            temp_path = temp_file.name
            writer = csv.DictWriter(
                temp_file,
                fieldnames=["document_name", "page_number", "embedding", "context"],
            )
            writer.writeheader()
            for page_number, embedding, context in zip(page_numbers, embeddings, contexts):
                writer.writerow(
                    {
                        "document_name": document_name,
                        "page_number": page_number,
                        "embedding": json.dumps(embedding, separators=(",", ":")),
                        "context": context,
                    }
                )
        os.replace(temp_path, file_path)
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def load_embeddings_from_csv(file_path: str) -> List[dict]:
    """Load cached rows, decoding page numbers and JSON-serialized vectors."""
    rows = []
    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as csv_file:
        for line_number, row in enumerate(csv.DictReader(csv_file), start=2):
            try:
                rows.append(
                    {
                        "document_name": row["document_name"],
                        "page_number": int(row["page_number"]),
                        "embedding": json.loads(row["embedding"]),
                        "context": row["context"],
                    }
                )
            except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
                raise ValueError(
                    f"Invalid embedding CSV row {line_number} in {file_path}"
                ) from exc
    return rows
