# Write a script that loads successively larger data files and merges them into larger training sets.
# For each training set, let's track training time, prediction time, and accuracy.
import glob
import os
import pickle
import time

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
import matplotlib.pyplot as plt
from typing import Any, Dict
# ---------------------------------------------------------------------------
# Global storage for round measurements
# ---------------------------------------------------------------------------
measurements = []  # each entry: {'round': int, 'train': float, 'predict': float, 'accuracy': float, 'report': dict, 'size': int}


def learn(df: pd.DataFrame, round_idx: int):
    """Train and evaluate a language‑prediction model on ``df``.

    The function follows the step‑by‑step instructions from the assignment:
    1️⃣  Record the round index.
    2️⃣  Split the DataFrame into ``code`` (features) and ``language`` (labels).
    3️⃣  Perform a train/test split (80 % train, 20 % test).
    4️⃣  Vectorise the training code with :class:`TfidfVectorizer` and transform the
        test code using the same vectoriser.
    5️⃣  Fit an ``SVC`` classifier, time the training.
    6️⃣  Predict the test labels, time the prediction.
    7️⃣  Compute ``accuracy_score`` and a full ``classification_report``.
    8️⃣  Persist the model to a temporary ``.pkl`` file and reload it to verify
        serialization works.
    9️⃣  Store all relevant metrics in the global ``measurements`` list.
    """
    meas: Dict[str, Any] = {"round": round_idx}
    print(f"\n=== Round {round_idx} ===")

    # 4️⃣ Split features/labels
    X = df["code"].astype(str).fillna("")
    y = df["language"].astype(str).fillna("unknown")
    meas["size"] = len(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 5️⃣ TF‑IDF vectorisation
    vectorizer = TfidfVectorizer()
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # 6️⃣ Train SVM and time it
    clf = SVC()
    start_train = time.time()
    clf.fit(X_train_vec, y_train)
    train_time = time.time() - start_train
    meas["train"] = train_time

    # 7️⃣ Save and reload model to ensure it works
    model_path = f"model_round_{round_idx}.pkl"
    with open(model_path, "wb") as f:
        pickle.dump((clf, vectorizer), f)
    # reload
    with open(model_path, "rb") as f:
        clf_loaded, _ = pickle.load(f)
    os.remove(model_path)  # clean up – not needed after verification

    # 8️⃣ Predict and time it
    start_pred = time.time()
    preds = clf_loaded.predict(X_test_vec)
    pred_time = time.time() - start_pred
    meas["predict"] = pred_time

    # 9️⃣ Metrics
    acc = accuracy_score(y_test, preds)
    report = classification_report(y_test, preds, output_dict=True)
    meas["accuracy"] = acc
    meas["report"] = report

    # 10️⃣ Append to global list and print a concise summary
    measurements.append(meas)
    print(f"Round {round_idx} – size: {meas['size']} – train: {train_time:.2f}s – predict: {pred_time:.2f}s – accuracy: {acc:.4f}")


# ---------------------------------------------------------------------------
# Load data files and run exactly three rounds (cumulative merging)
# ---------------------------------------------------------------------------
pattern = os.path.join("data", "datasets", "train-00000-5k*.parquet")
file_paths = glob.glob(pattern)
if len(file_paths) < 3:
    raise RuntimeError("Not enough data files to perform three rounds of training.")

df_cumulative = pd.DataFrame()
for idx, fp in enumerate(file_paths[:3]):  # only first three files → three rounds
    df_new = pd.read_parquet(fp)
    df_cumulative = pd.concat([df_cumulative, df_new], ignore_index=True)
    learn(df_cumulative, idx)

# ---------------------------------------------------------------------------
# Plot training time, prediction time, and accuracy vs. dataset size
# ---------------------------------------------------------------------------
sizes = [m["size"] for m in measurements]
train_times = [m["train"] for m in measurements]
predict_times = [m["predict"] for m in measurements]
accuracies = [m["accuracy"] for m in measurements]

fig, ax1 = plt.subplots()
ax1.plot(sizes, train_times, marker="o", label="Train time (s)", color="tab:blue")
ax1.plot(sizes, predict_times, marker="s", label="Predict time (s)", color="tab:orange")
ax1.set_xlabel("Dataset size (rows)")
ax1.set_ylabel("Time (seconds)")
ax1.tick_params(axis="y")

ax2 = ax1.twinx()
ax2.plot(sizes, accuracies, marker="^", label="Accuracy", color="tab:green")
ax2.set_ylabel("Accuracy (fraction)")
ax2.tick_params(axis="y")

# Combine legends from both axes
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines + lines2, labels + labels2, loc="upper left")

plt.title("Supervised learning: training time, prediction time, and accuracy vs. dataset size")
plt.tight_layout()
plt.savefig("supervised.png")
print("Plot saved to supervised.png")
print("DONE")

# Load all data files matching 'data/datasets/train-00000-5k*.parquet'.
# For each file loaded, merge the latest data file with the merged data to date,
# and call the learn function with the dataframe and the index of the file in the list of files.


# If I have measurements in Python like a list of dictionaries such as:
# [{'round': 0, 'train': 32.76, 'predict': 2.13, 'accuracy': 0.78},....]
# Let us plot lines on the same graph for train time, predict time, and accuracy using python.  Use matplotlib.
# Add a legend.  Add axis labels.  Add a title.
# Let us save the plot to a file "supervised.png" before showing the plot.




