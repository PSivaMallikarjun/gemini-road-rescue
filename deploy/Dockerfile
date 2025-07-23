FROM python:3.10-slim

WORKDIR /app

# Install system deps
RUN apt-get update && apt-get install -y ffmpeg

# Copy code
COPY . .

# Install Python deps
RUN pip install --upgrade pip && \
    pip install -r backend-fastapi-mcp/requirements.txt

# Expose and run
EXPOSE 8000
CMD ["uvicorn", "backend-fastapi-mcp.main:app", "--host", "0.0.0.0", "--port", "8000"]
