FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*

WORKDIR /app

ENV PYTORCH_HOST="download.pytorch.org"
ENV PYTORCH_PATH="/whl/cpu"
ENV LLAMA_REPO_HOST="github.com"
ENV LLAMA_REPO_PATH="/ggml-org/llama.cpp.git"

RUN pip install --no-cache-dir torch --index-url "https://${PYTORCH_HOST}${PYTORCH_PATH}"

RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    httpx \
    safetensors \
    gguf \
    huggingface_hub \
    transformers \
    sentencepiece \
    protobuf \
    pyyaml

RUN git clone --depth 1 --filter=blob:none --sparse "https://${LLAMA_REPO_HOST}${LLAMA_REPO_PATH}" /opt/llama.cpp \
    && cd /opt/llama.cpp \
    && git sparse-checkout set --no-cone /convert_lora_to_gguf.py /convert_hf_to_gguf.py /conversion /gguf-py \
    && pip install --no-cache-dir -e /opt/llama.cpp/gguf-py

COPY server.py .
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8090"]

