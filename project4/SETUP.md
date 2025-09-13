# Ducky Setup Guide

Configure Ducky to use the aitools-llm-proxy service for AI assistance.

## Setup

### Required Host Setup

1. **Install dependencies**:
   ```bash
   uv sync
   ```

2. **Get credentials from instructor** (username + 4-digit PIN)

3. **Run setup tool**:
   ```bash
   uv run python ducky-setup.py --username YOUR_USERNAME --pin YOUR_PIN --verify
   ```

4. **Verify .env created**:
   ```bash
   ls -la .env
   ```

### Container Runtime
```bash
docker build -t cs5740-project-requirements .
docker run -p 8501:8501 cs5740-project-requirements
```

## Setup Tool Options

### Basic Usage
```bash
python ducky-setup.py --username <username> --pin <pin>
```

### Verify Token
```bash
python ducky-setup.py --username alice --pin 1234 --verify
```

### Custom Proxy
```bash
python ducky-setup.py --username alice --pin 1234 --proxy-url http://different.server:8080
```

## What Setup Does

1. Registers username/PIN with aitools-llm-proxy
2. Receives JWT token for API access
3. Creates `.env` file with configuration

## Troubleshooting

### Registration Failed
- Check username and PIN with instructor
- Verify PIN is exactly 4 digits
- Try again if service is busy

### Token Verification Failed
- Check internet connection
- Verify proxy server accessible: http://aitools.cs.vt.edu:7860
- Contact instructor if problems persist

### Ducky Won't Start
- Ensure setup tool ran successfully
- Check `.env` file exists
- Re-run setup if needed

## Security Notes

- Never share your JWT token
- Keep username/PIN secure
- JWT tokens expire after 7 days - re-run setup when needed
