HELLO

# CS5740 Project 2: Machine Learning with AI Tools

## Overview

This project combines two learning goals:

- **Machine Learning**: Practice supervised and unsupervised algorithms using the Parquet GitHub dataset
- **AI-Assisted Development**: Use AITools-Chat to generate code in unfamiliar domains

The dataset contains 25,000 code files (5 parquet files × 5,000 files each) with columns: `code`, `repo_name`, `path`, `language`, `license`, `size`.

---

# Project 2 – Machine Learning Assignment Checklist

## Setup Phase

- [ ] **Fork & Clone Repository**

  - Fork the _Project 2_ GitLab repository from the provided link
  - Clone the fork to a local `cs5740-project2` folder
  - Navigate to the project directory

- [ ] **Set Up Development Environment**

  - Open the project in VS Code (or PyCharm)
  - Ensure Docker Desktop is installed and running
  - Login to the CS VT Docker registry `docker login container.cs.vt.edu`

- [ ] **Build & Run Docker Container**

  - Build image: `docker build -t cs5740-project2 .`
  - Run container: `docker run -it -v .:/app cs5740-project2`

- [ ] **Verify Base Code Runs**
  - Inside the container, run: `uv run python tfidf_example.py`
  - Should produce TF-IDF output without errors

## Part 1: Unsupervised Learning

- [ ] **Use Cline for Code Generation**

  - Open Visual Studio Code with the Cline extension installed
  - Ask for help implementing clustering algorithm in `unsupervised.py`

- [ ] **Complete unsupervised.py**
  - Implement clustering algorithm on the dataset
  - Generate clusters from the GitHub code files
  - Include 10 sample code snippets per cluster (≤ 100 characters each, no newlines)
  - Using python, include and output a cluster theory paragraph explaining how clusters are formed/defined

## Part 2: Supervised Learning

- [ ] **Use Cline for Code Generation**

  - Open Visual Studio Code with the Cline extension installed
  - Ask for help implementing language prediction model in `supervised.py`

- [ ] **Complete supervised.py**

  - Implement supervised learning to predict language from code
  - Perform exactly 3 training rounds with increasing dataset sizes
  - Track training time, prediction accuracy, and dataset size
  - Hint: ask for the accuracy to be expressed as a percentage rather than 0..1

- [ ] **Generate supervised.png**
  - Write code to create a plot showing training metrics vs dataset size
  - Include training time, prediction accuracy, and data points
  - Save as `supervised.png` file

## Submission Phase

- [ ] **Push Code to Repository**

  - Add all changes: `git add .`
  - Commit changes: `git commit -m "Complete Project 2 ML assignment"`
  - Push to repository: `git push origin main`

- [ ] **Invite Collaborators**

  - Go to you repository settings on `git.cs.vt.edu`
  - Add `quanzhif@vt.edu` as developer/collaborator
  - Add `mughees@vt.edu` as developer/collaborator

- [ ] **Prepare Docker Image**

  - Rebuild image: `docker build -t cs5740-project2 .`
  - Tag with registry: `docker tag cs5740-project2 container.cs.vt.edu/<studentname>/cs5740-project2`
  - Replace `<studentname>` with your actual student name (email prefix)

- [ ] **Push Docker Image**

  - Push to registry: `docker push container.cs.vt.edu/<studentname>/cs5740-project2`
  - Wait for push to complete successfully

- [ ] **Submit to Canvas**
  - Submit image name: `container.cs.vt.edu/<studentname>/cs5740-project2`
  - **CRITICAL**: Submit before grace period ends or assignment won't be graded

## Final Verification

- [ ] **Test Your Submission**
  - Pull your own image: `docker pull container.cs.vt.edu/<studentname>/cs5740-project2`
  - Run container: `docker run -it container.cs.vt.edu/<studentname>/cs5740-project2`
  - Verify: `uv run python unsupervised.py` works
  - Verify: `uv run python supervised.py` works
  - Verify: `supervised.png` file exists and is viewable

## Key Reminders

- **Use exactly 3 rounds** for supervised learning (not more - takes too long)
- **Label conversations correctly** in AITools-Chat service
- **Don't forget Canvas submission** - this is how grading happens
- **Docker image must work** - instructors will pull and run your container
- **Add collaborators** to repository or they can't review your work

## Grading Commands

The instructors will run these commands to grade your work:

```bash
docker pull container.cs.vt.edu/<studentname>/cs5740-project2
docker run -it container.cs.vt.edu/<studentname>/cs5740-project2
uv run python unsupervised.py
uv run python supervised.py
# They will also copy and inspect supervised.png
```

Make sure these all work perfectly before submitting!

---

# Key Learning Points

- AI tools accelerate development in unfamiliar domains but require human oversight
- Understanding problem requirements remains essential when using AI assistance
- Supervised learning predicts known categories; unsupervised learning discovers hidden patterns
- Larger datasets typically improve accuracy but increase computational cost
