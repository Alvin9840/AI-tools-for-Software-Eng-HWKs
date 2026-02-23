# CS5740 Project: Coding Ducky with AI - Student Assignment

## Overview
The goal of this project is to use AI tools like Cline to explore how LLMs can be used both to code applications and within applications. You will be implementing RAG for the "Quick Chat" page for "Ducky", the coding assistant, focusing on AI-powered code development features.

## Deliverables
1. **REQUIRED**: Invite `kbhateja@vt.edu`, `nawarwali@vt.edu`, and `yuhangzheng@vt.edu` as developers/collaborators on your repository
2. **SUBMIT**: Your updated code files to GitLab

## Getting Started

### Step 1: Fork and Clone
Fork the provided starting repository and clone it to your computer. **YOU MUST** invite `kbhateja@vt.edu`, `nawarwali@vt.edu`, and `yuhangzheng@vt.edu` as Developer roles to your GitLab repository.

### Step 2: Development Environment
Load the project in VS Code. We recommend using Cline as your AI assistant for this project. Your IDE acts as a file editor while Python execution happens in the Docker container.

### Step 3: Application Setup
Copy your `.env` file from your cs5740-project-requirements repository.  Feel free to copy over your completed files from Projects 4 & 5 if you want to keep building a complete application; otherwise, you can focus on only making changes to Quick Chat for this project.

### Step 4: Docker Setup
Build and run your Docker container:
```bash
docker build -t cs5740-project-rag .
docker run -p 8501:8501 -v .:/app cs5740-project-rag
```

### Step 5: Application Access
The Streamlit application will be available at: http://localhost:8501

## Submission Process

### Step 1: Rebuild Your Image
```bash
docker build -t cs5740-project-rag .
```

### Step 2: Verify Your Submission
```bash
docker run -p 8501:8501 -v .:/app cs5740-project-rag
```

### Step 3: Push changes to GitLab
```
git add <any files that you edited>
git commit -m "Commit message"
git push
```

## Success Tips
1. **Start with the prompts** - Get the three prompt functions working first
2. **Build incrementally** - Implement one feature at a time
3. **Test frequently** - Use the Docker container to test your changes
4. **Study the existing code** - Look at other pages for Streamlit patterns
5. **Use AI effectively** - Let AI tools help with implementation while you focus on architecture

Good luck with your implementation!
