# 🐥 Ducky - AI-Powered Software Developer Assistant
**Version 2025.09**

Ducky is an AI-powered software development assistant built with Streamlit. It provides intelligent assistance for coding, learning software development concepts, and generating comprehensive requirements documentation with project planning capabilities.

## ✨ Features

### 💬 Quick Chat
- Interactive AI chat for software development questions
- Code debugging and review assistance  
- Real-time streaming responses
- Contextual conversations focused on development topics

### 🎓 Learning Topics
- Generate educational content at different learning levels
- Create course syllabi and learning materials
- Comprehensive explanations with examples and best practices
- Customizable response formats (bullet points, articles, syllabi)

### 📓 Requirements Engineering
- **Requirements Documents**: Generate Business Problem Statements, Vision Statements, Ecosystem Maps, and RACI Matrices
- **Studio Plans**: AI-generated Engineering Project Plans and Risk Mitigation Plans
- **Document Management**: Save, browse, download, and organize all generated documents
- **Advanced Workflows**: Generate 3+ requirements documents to unlock comprehensive project planning
- **File Persistence**: All documents saved with timestamps and metadata

## 🚀 Quick Start

### Student Development Workflow

**IMPORTANT: You MUST run these steps on your HOST machine first:**

```bash
# 1. Install dependencies on HOST
uv sync

# 2. Get credentials from instructor and run setup on HOST
uv run python ducky-setup.py --username YOUR_USERNAME --pin YOUR_PIN --verify
```

**Then choose your runtime:**

#### Option A: Direct Local Development
```bash
# Start Ducky directly on host
uv run streamlit run 🏠_Home.py
# Access at http://localhost:8501
```

#### Option B: Container Runtime  
```bash
# Build and run container (auto-starts application)
docker build -t ducky .
docker run -p 8501:8501 ducky
# Access at http://localhost:8501
```

### Grading Workflow

**For instructors/graders:**

```bash
# 1. Generate your grading .env file once
uv run python ducky-setup.py --username GRADER_USERNAME --pin GRADER_PIN

# 2. Copy your .env into each student submission
cp .env /path/to/student-submission/

# 3. Grade each submission - container auto-starts
cd /path/to/student-submission/
docker build -t student-ducky .
docker run -p 8501:8501 student-ducky
# Application starts automatically at http://localhost:8501
```

### Critical Setup Requirements

⚠️ **Students must complete these steps on HOST before containerization:**

1. **`uv sync`** - Install all dependencies locally
2. **`uv run python ducky-setup.py`** - Generate .env with authentication tokens  
3. **Verify .env exists** - Container needs this file to run

🎯 **Why this workflow:**
- **Host setup required**: Setup tool needs internet access to register with aitools-llm-proxy
- **Container convenience**: Consistent runtime environment, auto-starts for grading
- **Token security**: Each user gets their own authentication tokens

## 🏗️ Architecture

### Modern Project Structure
```
ducky/
├── ui/                          # User interface components
│   ├── components/              # Reusable UI components
│   └── interactions/            # User interaction handlers
├── services/                    # Core business logic
│   ├── llm.py                  # LLM integration
│   ├── prompts.py              # AI prompt templates
│   └── requirements.py         # Requirements management
├── pages/                       # Streamlit pages
│   ├── 1_💬_Quick_Chat.py     # Interactive AI chat
│   ├── 2_🎓_Learning_Topics.py # Educational content
│   └── 3_📓_Requirements.py    # Requirements engineering
├── data/                        # Data storage
│   └── requirements/           # Generated documents
└── static/                      # Static assets
```

### Technologies
- **Frontend**: Streamlit with modern UI components
- **AI Integration**: OpenAI-compatible APIs via aitools-llm-proxy
- **Package Management**: UV with modern Python packaging
- **Containerization**: Docker with cs5740-base image

## 🛠️ Development

### Requirements
- Python 3.12+
- UV package manager (recommended) or pip
- Access to aitools-llm-proxy service

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd cs5740-project4

# Setup with UV (recommended)
uv sync

# Or with pip
pip install -r requirements.txt
```

### Configuration
Run the setup tool to configure your environment:
```bash
python ducky-setup.py --username YOUR_USERNAME --pin YOUR_PIN --verify
```

This creates a `.env` file with your API configuration.

## 📋 Requirements Engineering Workflow

1. **Generate Requirements Documents**
   - Create Business Problem Statements, Vision Statements, etc.
   - Each document is automatically saved with timestamps

2. **Accumulate Domain Knowledge**  
   - Generate 3+ different requirement document types
   - Build comprehensive understanding of your project

3. **Generate Studio Plans**
   - **Engineering Project Plan**: Technical architecture and implementation phases
   - **Risk Mitigation Plan**: Comprehensive risk analysis and strategies
   - Uses all previous requirements as context for detailed planning

4. **Document Management**
   - Browse and select any generated document
   - Download documents for external use
   - Clear individual selections or all files

## 🔧 Configuration Options

### LLM Settings
- **Model**: `openai--gpt-oss-120b` (120B parameter model)
- **Base URL**: `http://aitools.cs.vt.edu:7860/opensource/v1`
- **Authentication**: JWT tokens via aitools-llm-proxy

### Token Limits
- **Standard Documents**: 1,600 tokens (requirements, chat, learning)
- **Studio Documents**: 50,000 tokens (project plans, risk mitigation)

## 🆘 Troubleshooting

### Setup Issues
- **Invalid token errors**: Re-run `ducky-setup.py` with your credentials
- **Connection issues**: Verify aitools-llm-proxy is accessible
- **Permission errors**: Check file permissions in project directory

### Runtime Issues  
- **Logo not displaying**: Verify `static/logo.png` exists
- **Documents not saving**: Check `data/requirements/` directory permissions
- **Import errors**: Ensure all dependencies are installed

## 📖 Documentation

- **[SETUP.md](SETUP.md)**: Detailed setup and configuration guide
- **UI Components**: See `ui/` directory for component documentation
- **Services**: See `services/README.md` for service architecture

## 🤝 Contributing

This project follows modern Python development practices:
- **Code Organization**: Clear separation of UI, services, and data layers
- **Type Hints**: Full type annotations throughout
- **Documentation**: Comprehensive docstrings and comments
- **Error Handling**: Robust error handling with user-friendly messages

## 📄 License

See [LICENSE](LICENSE) file for details.
