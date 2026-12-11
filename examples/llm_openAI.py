import os
import requests

from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------------------------
# 1. Load and validate the OpenAI API key
# ---------------------------------------------------------------------------
# Read credentials from the local .env file rather than hard-coding them here.
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Check whether the key is present and looks like an OpenAI project key.
if not api_key:
    print("No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!")
elif not api_key.startswith("sk-proj-"):
    print("An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")

# ---------------------------------------------------------------------------
# 2. Send a chat completion request with the requests library
# ---------------------------------------------------------------------------
# The API key authenticates the request; the payload contains the model and prompt.
headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

payload = {
    "model": "gpt-6-luna",
    "reasoning_effort": "none",
    "messages": [
        {"role": "user", "content": "Tell me a fun fact"}]
}

# Post the prompt to the chat completions endpoint and print the generated text.
response = requests.post(
    "https://api.openai.com/v1/chat/completions",
    headers=headers,
    json=payload
)

print(response.json()["choices"][0]["message"]["content"])

# ---------------------------------------------------------------------------
# 3. Send the same prompt with the official OpenAI Python SDK
# ---------------------------------------------------------------------------
# The SDK reads OPENAI_API_KEY from the environment loaded above.
openai = OpenAI()

# This is a separate API request from the requests-library example.
response = openai.chat.completions.create(model="gpt-6-luna", reasoning_effort="none", messages=[{"role": "user", "content": "Tell me a fun fact"}])

print(response.choices[0].message.content)

# ---------------------------------------------------------------------------
# 4. Configure and call Gemini through its OpenAI-compatible endpoint
# ---------------------------------------------------------------------------
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

# Load the Gemini key separately; it is optional if you are not running this example.
load_dotenv(override=True)
google_api_key = os.getenv("GOOGLE_API_KEY")

# Check for a configured key and warn if it has an unexpected prefix.
if not google_api_key:
    print("No API key was found - please be sure to add your key to the .env file, and save the file! Or you can skip the next 2 cells if you don't want to use Gemini")
elif not google_api_key.startswith(("AIz", "AQ.")):
    print("An API key was found, but it doesn't start with AIz or AQ.")
else:
    print("API key found and looks good so far!")


gemini = OpenAI(base_url=GEMINI_BASE_URL, api_key=google_api_key)

# Make a separate request to Gemini and print its generated response.
response = gemini.chat.completions.create(model="gemini-3.1-flash-lite", messages=[{"role": "user", "content": "Tell me a fun fact"}])

print(response.choices[0].message.content)