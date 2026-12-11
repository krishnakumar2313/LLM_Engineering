# ============================================================================
# 1. Load configuration and initialize the OpenAI client
# ============================================================================
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
import markdown

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load the API key from the local .env file and configure the client.
load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
openai = OpenAI(api_key=api_key)

# ============================================================================
# 2. Define the test-case instructions and target webpage
# ============================================================================
# The system prompt sets the QA role and expected output quality.
system_prompt1 = """You are a senior QA engineer.
Your job is to validate webpages by writing clear, thorough, and structured test cases."""

# The user prompt describes the information and test coverage to request.
user_prompt1 = """
Please generate comprehensive test cases for the following webpage.

### Webpage Details
- **Page Name / URL:** [e.g., User Login Page / https://example.com/login]
- **Page Purpose:** [e.g., Allows registered users to log in and reset forgotten passwords]

### Elements / Requirements / HTML
[Paste the webpage requirements, user stories, acceptance criteria, or HTML structure here]

### Test Case Requirements
Please include test cases covering:
1. **Functional Testing:** Core features and expected happy-path behaviors.
2. **Negative & Edge Cases:** Invalid inputs, boundary values, empty fields, and error handling.
3. **UI/UX Validation:** Layout, responsiveness, alignment, and visible error messages.
4. **Security & Accessibility (if applicable):** Input sanitization, keyboard navigation, and screen reader labels.

### Output Format
Present the test cases in a Markdown table with the following columns:
- Test Case ID
- Test Scenario
- Preconditions
- Test Steps
- Expected Result
- Priority (High / Medium / Low)
"""

# Choose the webpage whose test cases should be generated.
# website = "https://www.flipkart.com/"
website ="https://nriebiz.licindia.in/D2CPM/?site=Li4vRDJDUE0=&lang=null#Login"

# ============================================================================
# 3. Assemble the chat messages
# ============================================================================
# Send the QA instructions as the system message and webpage details as the user message.
messages = [{"role": "system", "content": system_prompt1},
        {"role": "user", "content": user_prompt1 + website}] # fill this in

# ============================================================================
# 4. Request test cases from OpenAI
# ============================================================================
# Ask the configured model to generate test cases from the prompts above.
response = openai.chat.completions.create(
        model = "gpt-6-luna",
        reasoning_effort = "none",
        messages=messages)

# ============================================================================
# 5. Convert the Markdown response into a standalone HTML page
# ============================================================================
# The tables extension renders the model's Markdown table as an HTML table.
import markdown
content = response.choices[0].message.content
html_body = markdown.markdown(content, extensions=["tables"])

# Wrap the generated HTML body with document metadata and basic table styling.
html_page = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Test Cases</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
    th {{ background-color: #f4f4f4; }}
  </style>
</head>
<body>
  {html_body}
</body>
</html>"""

# ============================================================================
# 6. Save and display the generated test cases
# ============================================================================
# Write the page to the project's outputs folder so it can also be opened in a browser.
with open(OUTPUT_DIR / "test_cases.html", "w", encoding="utf-8") as f:
    f.write(html_page)

# Render the page in notebook environments that support IPython display.
from IPython.display import HTML, display
display(HTML(html_page))



# ============================================================================
# 7. Configure the local Ollama-compatible API
# ============================================================================
# Ollama must be running locally and expose its OpenAI-compatible endpoint.
OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')

# ============================================================================
# 8. Generate test cases with Ollama and save the page
# ============================================================================
# Send the same QA prompts to the selected local model.
responsefromollama = ollama.chat.completions.create(model="llama3.2", messages = [{"role": "system", "content": system_prompt1},
        {"role": "user", "content": user_prompt1 + website}])
content = responsefromollama.choices[0].message.content

# Save the prepared HTML page using a separate Ollama-named output file.
with open(OUTPUT_DIR / "test_casesfromollama.html", "w", encoding="utf-8") as f:
    f.write(html_page)