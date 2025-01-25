import glob

import glob

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer

# Load all data files matching 'data/datasets/train-00000-5k-2*.parquet'.
# Merge those dataframes into a single dataframe "df".

# Get the list of file paths matching the pattern

# Initialize an empty list to store the dataframes

# Iterate over each file path, read them in (parquet files) and append them to the list

# Concatenate all the dataframes into a single dataframe

# Define a variable code_snippets (from data frames's "code" attribute)

# Define labels (from dataframe's "language" attribute)

# Convert code snippets to TF-IDF features using TfidfVectorizer
# Display the shape of the TF-IDF features

# Perform K-Means clustering

# Group the code snippets into clusters.  A cluster is a dictionary with the cluster number as the key and a list of code snippets as the value.

# Iterate through each cluster and print the cluster's label and the first 5 code snippets in the cluster.
# Use up to 100 characters to print for each snippet.
# If any example snippet has embedded newline characters, eliminate them and replace with a space.


# Print the number of clusters
# Print the number of code snippets in each cluster
# Print the number of code snippets in each language in each cluster
# Print the number of code snippets in each language across all clusters

my_cluster_theory = """
TODO: Write some English here that explains how you think each cluster is defined.
TODO: This is a placeholder for your answer; replace it with your own text.
TODO: This is a requirement that you need to complete - it is graded.
"""
print(f "Cluster Theory:\n\n{my_cluster_theory}\n\n")