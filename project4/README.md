# 🐥 Ducky - AI-Powered Software Developer Assistant

AI-powered software development assistant built with Streamlit. Provides interactive chat, learning materials generation, and comprehensive requirements engineering capabilities.

## Features

- **💬 Quick Chat**: Interactive AI chat for development questions and code review
- **🎓 Learning Topics**: Generate educational content and course materials  
- **📓 Requirements Engineering**: Generate business documents, vision statements, project plans, and risk assessments

## Setup

1. **Install dependencies**:
   ```bash
   uv sync
   ```

2. **Configure with credentials from instructor**:
   ```bash
   uv run python ducky-setup.py --username YOUR_USERNAME --pin YOUR_PIN --verify
   ```

## Docker Workflow

```bash
# Build the image
docker build -t cs5740-project-requirements .

# Tag for your container registry (replace 'studentname' with your username)
docker tag cs5740-project-requirements container.cs.vt.edu/studentname/cs5740-project-requirements

# Push to container registry
docker push container.cs.vt.edu/studentname/cs5740-project-requirements
```

## Project Structure
```
ducky/
├── ui/                    # User interface components
├── services/              # Business logic and LLM integration
├── pages/                 # Streamlit pages
├── data/                  # Generated documents storage
└── static/                # Assets
```

## Architecture

- **Frontend**: Streamlit
- **AI Integration**: OpenAI-compatible APIs via aitools-llm-proxy  
- **Package Management**: UV
- **Containerization**: Docker

## Requirements Engineering Workflow

1. Generate requirements documents (Business Problem Statement, Vision Statement, etc.)
2. Create 3+ different document types to build domain knowledge
3. Generate comprehensive Studio Plans (Engineering Project Plan, Risk Mitigation Plan)
4. Browse, download, and manage all generated documents
