import os
import glob

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import silhouette_score

# ---------------------------------------------------------------------------
# Load all parquet files under ``data/datasets`` that match the pattern
# ``train-00000-5k-*.parquet`` and merge them into a single DataFrame ``df``.
# ---------------------------------------------------------------------------

# Build the search pattern – using ``os.path.join`` ensures proper path handling on
# Windows.  All five training files are loaded.
pattern = os.path.join("data", "datasets", "train-00000-5k-*.parquet")
file_paths = glob.glob(pattern)

# Read each parquet file into a DataFrame and collect them.
dfs = []
for fp in file_paths:
    dfs.append(pd.read_parquet(fp))

# Concatenate into a single DataFrame.
df = pd.concat(dfs, ignore_index=True)

# ---------------------------------------------------------------------------
# Prepare the data for clustering.
# ---------------------------------------------------------------------------
code_snippets = df["code"].astype(str).fillna("")
labels = df["language"].astype(str).fillna("unknown")

# Convert the code snippets to TF‑IDF features.
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(code_snippets)
print(f"TF‑IDF matrix shape: {tfidf_matrix.shape}")

# ---------------------------------------------------------------------------
# Perform K‑Means clustering – automatically select the best ``k``.
# ---------------------------------------------------------------------------
# Evaluate silhouette scores for a range of cluster counts (2‑10).  The
# silhouette score measures how well each point lies within its cluster; a
# higher score indicates more distinct, well‑separated clusters.
best_score = -1.0
best_k = 2
for k in range(2, 11):
    # ``n_init='auto'`` uses the default heuristic for the number of initializations.
    km = KMeans(n_clusters=k, random_state=42, n_init='auto')
    labels_k = km.fit_predict(tfidf_matrix)
    # Silhouette is only defined if there is more than one label and each
    # cluster contains at least one sample.
    try:
        score = silhouette_score(tfidf_matrix, labels_k)
    except Exception:
        # In pathological cases (e.g., a cluster with a single point) the
        # metric may raise; skip such k.
        continue
    if score > best_score:
        best_score = score
        best_k = k

print(f"Chosen number of clusters (k) = {best_k} with silhouette score = {best_score:.4f}")

num_clusters = best_k
kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init='auto')
cluster_ids = kmeans.fit_predict(tfidf_matrix)

# ---------------------------------------------------------------------------
# Organise snippets by cluster.
# ---------------------------------------------------------------------------
clusters = {i: [] for i in range(num_clusters)}
for idx, cid in enumerate(cluster_ids):
    clusters[cid].append(code_snippets.iloc[idx])

# ---------------------------------------------------------------------------
# Reporting – print a brief overview of each cluster.
# ---------------------------------------------------------------------------
for cid, snippets in clusters.items():
    print(f"\nCluster {cid} (size: {len(snippets)}):")
    # Show up to five example snippets, cleaned and truncated.
    for example in snippets[:5]:
        cleaned = " ".join(example.splitlines())  # replace newlines with space
        truncated = cleaned[:100]
        print(f"  - {truncated}")

# ---------------------------------------------------------------------------
# Additional statistics.
# ---------------------------------------------------------------------------
print("\n--- Cluster Statistics ---")
print(f"Number of clusters: {num_clusters}")
for cid, snippets in clusters.items():
    print(f"Cluster {cid}: {len(snippets)} snippets")

# Language distribution per cluster
print("\nLanguage distribution per cluster:")
for cid, snippets in clusters.items():
    # Find the original indices belonging to this cluster
    idxs = [i for i, c in enumerate(cluster_ids) if c == cid]
    langs = labels.iloc[idxs]
    lang_counts = langs.value_counts()
    print(f"Cluster {cid}:")
    for lang, cnt in lang_counts.items():
        print(f"  {lang}: {cnt}")

# Overall language distribution
print("\nOverall language distribution across all data:")
overall_counts = labels.value_counts()
for lang, cnt in overall_counts.items():
    print(f"{lang}: {cnt}")

my_cluster_theory = """
I used TF-IDF features and used K-Means to group files with similar token patterns. I tested k from 2 to 10 and selected
k = 9, which yielded the best silhouette score = 0.0129. 

After examining the clustering results, I found that some clusters were well-defined, while others were less distinct. 
For example, Cluster 2 was dominated by C# files, and Cluster 5 was largely composed of Markdown files. 
In contrast, Clusters 3 and 7 contained a mixture of different language categories. 
The better-defined clusters generally had more homogeneous programming-language distributions.

I believe that the mixed clusters were mainly caused by the imbalanced distribution of file types in the dataset, 
and some may be influenced by comments, license text, imports, boilerplate or similar token patterns such as in cluster 0 and 3. 
Overall, despite the relatively low silhouette score and some overlap between clusters, 
choosing k = 9 was reasonable because it produced several meaningful, language-focused clusters.
"""
print(f"Cluster Theory:\n\n{my_cluster_theory}\n\n")