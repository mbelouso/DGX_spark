#!/bin/bash

# Script to launch nemotron LLM


docker run -d --name nim-arm64 \
  --gpus all \
  --ipc=host \
  --platform linux/arm64 \
  -e NGC_API_KEY=$NGC_API_KEY \
  -v "$LOCAL_NIM_CACHE:/opt/nim/.cache" \
  -p 8000:8000 \
  nvcr.io/nim/nvidia/nemotron-3-nano:latest
