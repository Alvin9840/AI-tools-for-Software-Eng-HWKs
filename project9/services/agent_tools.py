"""Workspace-scoped file tools used by the conversational code agent."""

import re
from pathlib import Path


class SecurityError(Exception):
    """Raised when a path escapes the project working directory."""


def _workspace_root():
    return Path.cwd().resolve()


def validate_path(path_str: str) -> Path:
    """Resolve a path and ensure it remains under the current working directory."""
    try:
        root = _workspace_root()
        candidate = Path(path_str)
        if not candidate.is_absolute():
            candidate = root / candidate
        resolved = candidate.resolve()
        if not resolved.is_relative_to(root):
            raise SecurityError(f"Access denied - path outside working directory: {path_str}")
        return resolved
    except SecurityError:
        raise
    except Exception as exc:
        raise SecurityError(f"Invalid path: {path_str} - {exc}") from exc


def read_file(file_path: str) -> str:
    try:
        safe_path = validate_path(file_path)
        if not safe_path.exists():
            return f"Error: File not found: {file_path}"
        if not safe_path.is_file():
            return f"Error: Path is not a file: {file_path}"
        try:
            return safe_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return f"Error: Cannot read binary file as text: {file_path}"
    except SecurityError as exc:
        return f"Security Error: {exc}"
    except Exception as exc:
        return f"Error reading file: {exc}"


def write_file(file_path: str, content: str) -> str:
    try:
        safe_path = validate_path(file_path)
        safe_path.parent.mkdir(parents=True, exist_ok=True)
        safe_path.write_text(content, encoding="utf-8")
        return f"Successfully wrote {len(content)} characters to {file_path}"
    except SecurityError as exc:
        return f"Security Error: {exc}"
    except Exception as exc:
        return f"Error writing file: {exc}"


def list_files(directory_path: str = ".", recursive: bool = False) -> str:
    try:
        safe_path = validate_path(directory_path)
        if not safe_path.exists():
            return f"Error: Directory not found: {directory_path}"
        if not safe_path.is_dir():
            return f"Error: Path is not a directory: {directory_path}"

        if recursive:
            files = [str(item.relative_to(safe_path)) for item in safe_path.rglob("*") if item.is_file()]
        else:
            files = [f"{item.name}/" if item.is_dir() else item.name for item in safe_path.iterdir()]
        files.sort()
        if not files:
            return f"No files found in {directory_path}"
        return f"Files in {directory_path}:\n" + "\n".join(f"  - {name}" for name in files)
    except SecurityError as exc:
        return f"Security Error: {exc}"
    except Exception as exc:
        return f"Error listing files: {exc}"


def search_files(directory_path: str, pattern: str, case_sensitive: bool = False) -> str:
    try:
        safe_path = validate_path(directory_path)
        if not safe_path.exists():
            return f"Error: Directory not found: {directory_path}"
        if not safe_path.is_dir():
            return f"Error: Path is not a directory: {directory_path}"
        try:
            regex = re.compile(pattern, 0 if case_sensitive else re.IGNORECASE)
        except re.error as exc:
            return f"Error: Invalid regex pattern: {exc}"

        matches = []
        for file_path in safe_path.rglob("*"):
            if not file_path.is_file():
                continue
            try:
                for line_num, line in enumerate(file_path.read_text(encoding="utf-8").splitlines(), 1):
                    if regex.search(line):
                        matches.append((str(file_path.relative_to(safe_path)), line_num, line.strip()))
            except (UnicodeDecodeError, PermissionError):
                continue
        if not matches:
            return f"No matches found for pattern '{pattern}' in {directory_path}"

        result = f"Found {len(matches)} match(es) for '{pattern}':\n"
        current_file = None
        for file_name, line_num, line in matches:
            if file_name != current_file:
                current_file = file_name
                result += f"\n{file_name}:\n"
            result += f"  Line {line_num}: {line}\n"
        return result
    except SecurityError as exc:
        return f"Security Error: {exc}"
    except Exception as exc:
        return f"Error searching files: {exc}"


TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a file. The file must be within the current working directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to the file to read, relative to current directory"}
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write content to a file, creating it if it does not exist. The file must be within the current working directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Path to the file to write, relative to current directory"},
                    "content": {"type": "string", "description": "Content to write to the file"},
                },
                "required": ["file_path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a directory. Default is the current directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {"type": "string", "description": "Path to the directory to list", "default": "."},
                    "recursive": {"type": "boolean", "description": "Whether to list files recursively", "default": False},
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_files",
            "description": "Search for a text pattern in files within a directory. Supports regular expressions.",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory_path": {"type": "string", "description": "Path to the directory to search in"},
                    "pattern": {"type": "string", "description": "Text or regular expression to search for"},
                    "case_sensitive": {"type": "boolean", "description": "Whether the search should be case-sensitive", "default": False},
                },
                "required": ["directory_path", "pattern"],
            },
        },
    },
]

TOOL_FUNCTIONS = {
    "read_file": read_file,
    "write_file": write_file,
    "list_files": list_files,
    "search_files": search_files,
}


def load_persona(persona_path):
    """Load a persona file as UTF-8 text."""
    return Path(persona_path).read_text(encoding="utf-8")
