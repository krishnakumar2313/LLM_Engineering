# ============================================================================
# 1. Load environment configuration and read the OpenAI API key
# ============================================================================
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load values from .env, then retrieve the key without printing its value.
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# ============================================================================
# 2. Check that the API key is present and formatted as expected
# ============================================================================
# This checks the key's presence and basic formatting; it does not verify it with the API.
if not api_key:
    print("No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!")
elif not api_key.startswith("sk-proj-"):
    print("An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook")
elif api_key.strip() != api_key:
    print("An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")

# ============================================================================
# 3. Prepare the user prompt and chat message
# ============================================================================
# The messages list uses the role/content format expected by the chat API.
message = "Hello, GPT! This is my first ever message to you! Hi!"
messages = [{"role": "user", "content": message}]
messages

# ============================================================================
# 4. Send the prompt to OpenAI
# ============================================================================
# The client reads OPENAI_API_KEY from the environment loaded above.
openai = OpenAI()
response = openai.chat.completions.create(model="gpt-6-luna", reasoning_effort="none", messages=messages)
# Access the generated text from the first completion choice.
print(response.choices[0].message.content)
