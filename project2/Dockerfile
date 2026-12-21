FROM container.cs.vt.edu/steve72/cs5740-base:latest

WORKDIR /app

# Copy dependency manifests first
COPY .python-version pyproject.toml uv.lock* ./
RUN --mount=type=cache,target=/root/.cache/uv \
    if [ -f uv.lock ]; then uv sync --frozen --no-dev; else uv sync --no-dev; fi

# Copy project code last
COPY . .

# Set the default command to run bash
CMD ["bash"]
