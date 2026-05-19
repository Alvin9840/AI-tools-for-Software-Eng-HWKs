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

2. **Set up a .env file containing your credentials:**:
   ```bash
   uv run python ducky-setup.py
   ```

This configures Ducky to use the VT LLM service with the powerful `openai--gpt-oss-120b` model.

Be sure to add your VT LLM API key to the .env file.

3. **Run Ducky**:

```bash
uv run streamlit run 🏠_Home.py
```

Don't forget to connect to the VT VPN so that the chat functionality works!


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

```
- **Frontend**: Streamlit
- **AI Integration**: OpenAI-compatible APIs via aitools-llm-proxy  
- **Package Management**: UV
- **Containerization**: Docker
```

## Requirements Engineering Workflow

1. Generate requirements documents (Business Problem Statement, Vision Statement, etc.)
2. Create 3+ different document types to build domain knowledge
3. Generate comprehensive Studio Plans (Engineering Project Plan, Risk Mitigation Plan)
4. Browse, download, and manage all generated documents
