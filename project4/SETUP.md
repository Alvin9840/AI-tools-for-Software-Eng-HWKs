# Ducky Setup Guide
**Version 2025.09**

This guide explains how to configure Ducky to use the free aitools-llm-proxy service for cost-free AI assistance.

## Quick Setup

### REQUIRED: Host Machine Setup (All Students)

**⚠️ CRITICAL: These steps MUST be done on your HOST machine first, regardless of how you plan to run Ducky:**

1. **Install dependencies on HOST**:
   ```bash
   uv sync
   ```

2. **Get your credentials** from your instructor:
   - Username (e.g., `alice`)
   - 4-digit PIN (e.g., `1234`)

3. **Run the setup tool on HOST**:
   ```bash
   uv run python ducky-setup.py --username alice --pin 1234 --verify
   ```

4. **Verify .env file created**:
   ```bash
   ls -la .env  # Should show your .env file
   ```

### Runtime Options (After Host Setup)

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

### For Graders/Instructors

```bash
# 1. Create grader .env once
uv run python ducky-setup.py --username GRADER_USER --pin GRADER_PIN

# 2. Copy into each student submission
cp .env /path/to/student-submission/

# 3. Grade submission (auto-starts)
cd /path/to/student-submission/
docker build -t student-ducky .
docker run -p 8501:8501 student-ducky
```

**Why HOST setup is required:**
- The `ducky-setup.py` tool needs internet access to register with aitools-llm-proxy
- Containers need the `.env` file to exist before they start
- `uv sync` installs dependencies needed for the setup tool to run

That's it! Ducky will now use the free `openai--gpt-oss-120b` model through aitools-llm-proxy.

## Setup Tool Options

### Basic Usage
```bash
python ducky-setup.py --username <your_username> --pin <your_pin>
```

### Verify Token (Recommended)
```bash
python ducky-setup.py --username alice --pin 1234 --verify
```
This tests the token before writing the configuration file.

### Custom Proxy URL
```bash
python ducky-setup.py --username alice --pin 1234 --proxy-url http://different.server:8080
```

### Help
```bash
python ducky-setup.py --help
```

## What the Setup Tool Does

1. **Registers** your username/PIN with aitools-llm-proxy
2. **Receives** a secure JWT token for API access
3. **Backs up** your existing `.env` file (if any)
4. **Creates** a new `.env` file with:
   - `OPENAI_API_BASE_URL=http://aitools.cs.vt.edu:7860/opensource/v1`
   - `OPENAI_API_KEY=<your_jwt_token>`
   - `OPENAI_API_MODEL=openai--gpt-oss-120b`

## Benefits

- **Free**: No cost for students to use the AI assistant
- **Powerful**: Uses the `openai--gpt-oss-120b` model (120 billion parameters)
- **Local Embeddings**: Uses local sentence-transformers models for fast, offline semantic search
- **Secure**: JWT-based authentication with your unique credentials
- **Simple**: One-time setup, then Ducky works normally

## Embedding Configuration

Ducky supports two embedding modes for the "Ask the Pragmatic Programmer book" feature:

### Local Embeddings (Default)
- **Model**: `all-mpnet-base-v2` (~420MB download)
- **Quality**: High accuracy for semantic search
- **Speed**: Fast after initial model download
- **Cost**: Completely free
- **Privacy**: All processing happens locally

### OpenAI API Embeddings (Alternative)
- **Model**: `text-embedding-3-small` (1536 dimensions)
- **Quality**: Highest accuracy
- **Speed**: Network dependent
- **Cost**: Uses API credits through aitools-llm-proxy
- **Privacy**: Data sent to API

To switch between modes, change the `EMBEDDING_MODE` in your `.env` file:
```bash
# For local embeddings (default)
EMBEDDING_MODE=local

# For OpenAI API embeddings
EMBEDDING_MODE=openai
```

## Model Comparison

| Model | Size | Dimensions | Speed | Accuracy | Best For |
|-------|------|------------|--------|----------|----------|
| `all-mpnet-base-v2` | 420MB | 768 | Fast | High | Default choice |
| `all-MiniLM-L6-v2` | 90MB | 384 | Very Fast | Good | Slow laptops |
| OpenAI API | N/A | 1536 | Network | Highest | Maximum accuracy |

To change the local model, update `LOCAL_EMBEDDING_MODEL` in your `.env` file.

## Troubleshooting

### Registration Failed
- **Check your username and PIN** with your instructor
- **Verify the PIN is exactly 4 digits**
- **Try again** - the service might be temporarily busy

### Token Verification Failed
- **Check your internet connection**
- **Verify the proxy server is accessible**: http://aitools.cs.vt.edu:7860
- **Contact your instructor** if problems persist

### Ducky Won't Start
- **Make sure you ran the setup tool successfully**
- **Check the `.env` file exists** and has the correct format
- **Run setup again** if needed

## Advanced Usage

### Multiple Users
Each user needs their own username/PIN. Run setup separately:
```bash
python ducky-setup.py --username alice --pin 1234    # Alice's setup
python ducky-setup.py --username bob --pin 5678      # Bob's setup  
```

### Existing .env Files
The setup tool automatically backs up existing `.env` files with timestamps:
- `.env.backup.20250912_155530`

### Token Expiration
JWT tokens expire after 7 days. If Ducky stops working:
1. Run the setup tool again with your same credentials
2. This will generate a fresh token

## Development

To add the setup tool to other projects:
1. Copy `ducky-setup.py`
2. Add `httpx` to your dependencies
3. Modify the `.env` template in `write_env_file()` as needed

## Security Notes

- **Never share your JWT token** - it provides access to the AI service
- **Keep your username/PIN secure** - treat them like a password
- **Backup files are created locally** - they contain your previous tokens
- **JWT tokens expire** - re-run setup when needed (every ~7 days)
