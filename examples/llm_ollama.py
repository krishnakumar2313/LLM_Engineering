# ============================================================================
# 1. Check that the local Ollama service is reachable
# ============================================================================
import requests
from openai import OpenAI

# Query the local Ollama server and print its response.
response = requests.get("http://localhost:11434")
print(response.content)

# ============================================================================
# 2. Configure an OpenAI-compatible client for Ollama
# ============================================================================
# Ollama exposes a local endpoint compatible with the OpenAI chat API.
OLLAMA_BASE_URL = "http://localhost:11434/v1"
ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')

# ============================================================================
# 3. Request a fun fact from the llama3.2 model
# ============================================================================
# The model must be available in the local Ollama installation.
response = ollama.chat.completions.create(model="llama3.2", messages=[{"role": "user", "content": "Tell me a fun fact"}])
print(response.choices[0].message.content)

# ============================================================================
# 4. Request a fun fact from the deepseek-r1:1.5b model
# ============================================================================
# This is a separate request using a different locally available model.
response = ollama.chat.completions.create(model="deepseek-r1:1.5b", messages=[{"role": "user", "content": "Tell me a fun fact"}])
print(response.choices[0].message.content)