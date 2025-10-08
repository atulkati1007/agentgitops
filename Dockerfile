## Parent image
FROM python:3.10-slim

## Essential environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    UV_SYSTEM_PYTHON=1

## Work directory inside the docker container
WORKDIR /app

## Installing system dependancies
RUN apt-get update && \
    apt-get install -y curl build-essential && \
    pip install pipx && \
    pipx install uv && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

## Copying ur all contents from local to app
COPY . .

# Install dependencies using uv
RUN pipx run uv pip install .

# Used PORTS
EXPOSE 8501

# Run the app 
CMD ["streamlit", "run", "app/app.py", "--server.port=8501", "--server.address=0.0.0.0","--server.headless=true"]