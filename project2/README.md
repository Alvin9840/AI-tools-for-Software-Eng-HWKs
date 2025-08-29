# CS5740 Project 2: Machine Learning with AI Tools

## Overview

This project combines two learning goals:
- **Machine Learning**: Practice supervised and unsupervised algorithms using the Parquet GitHub dataset  
- **AI-Assisted Development**: Use AITools-Chat to generate code in unfamiliar domains

The dataset contains 25,000 code files (5 parquet files × 5,000 files each) with columns: `code`, `repo_name`, `path`, `language`, `license`, `size`.

---

## Setup

### 1. Fork the Repository

**Before anything else, fork the repository** from the VT Git server:

1. Go to https://git.cs.vt.edu/steve72/cs5740-project2
2. Click the "Fork" button to create your own copy
3. Clone YOUR forked repository (not the original):
   ```bash
   git clone https://git.cs.vt.edu/YOUR_USERNAME/cs5740-project2.git
   cd cs5740-project2
   ```

### 2. Build and run the Docker container
```bash
# Build the image
docker build -t cs5740-project2 .
```

**Get inside the container:**

**Linux/macOS:**
```bash
docker run -it -v $(pwd):/app cs5740-project2 /bin/bash
```

**Windows (PowerShell):**
```powershell
docker run -it -v ${PWD}:/app cs5740-project2
```

**Windows (Command Prompt):**
```cmd
docker run -it -v %cd%:/app cs5740-project2
```

You'll be dropped into the container shell. Now install dependencies:
```bash
uv sync
```

### 3. Test the setup
```bash
uv run python tfidf_example.py
```

Expected output:
```
  football   great      in         is         language   love       playing    programming python     
[[0.         0.         0.60465213 0.         0.         0.45985353 0.         0.45985353 0.45985353]
 [0.         0.49047908 0.         0.49047908 0.49047908 0.         0.         0.37302199 0.37302199]
 [0.62276601 0.         0.         0.         0.         0.4736296  0.62276601 0.         0.        ]]
```

---

## Assignments

### Part 1: Unsupervised Learning (`unsupervised.py`)
- **Goal**: Cluster similar code files without predefined categories
- **AI Tool Usage**: Chat with AITools-Chat, label conversations "Project 2 - ML - Unsupervised"  
- **Requirements**:
  - Working clustering algorithm
  - 10 sample code snippets (100 chars, no newlines) per cluster
  - Paragraph explaining cluster quality and formation

### Part 2: Supervised Learning (`supervised.py`)
- **Goal**: Predict programming language from code content
- **AI Tool Usage**: Chat with AITools-Chat, label conversations "Project 2 - ML - Supervised"
- **Constraint**: Perform exactly 3 training rounds (no more - too time consuming)
- **Requirements**:
  - Training algorithm with increasing dataset sizes
  - `supervised.png` plot showing training time, prediction accuracy vs. file count

---

## Submission

1. **Build and tag** your final container:
   ```bash
   docker build -t cs5740-project2 .
   docker tag cs5740-project2 container.cs.vt.edu/STUDENTNAME/cs5740-project2
   docker push container.cs.vt.edu/STUDENTNAME/cs5740-project2
   ```

2. **Submit the image name** `container.cs.vt.edu/STUDENTNAME/cs5740-project2` in Canvas

3. **Push your code** to the VT Git server (`git.cs.vt.edu`) and ensure your repository is up‑to‑date.

4. **Invite reviewers**: add `quanzhif@vt.edu` and `mughees@vt.edu` as developers/collaborators on your repository so they can access and review your work.

Replace `STUDENTNAME` with your VT email username (part before @).

---

## Key Learning Points

- AI tools accelerate development in unfamiliar domains but require human oversight
- Understanding problem requirements remains essential when using AI assistance  
- Supervised learning predicts known categories; unsupervised learning discovers hidden patterns
- Larger datasets typically improve accuracy but increase computational cost
