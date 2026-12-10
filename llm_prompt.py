# Step 1: Create your prompts
import os
from dotenv import load_dotenv
from openai import OpenAI
import markdown


load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
openai = OpenAI(api_key=api_key)

system_prompt1 = """You are a senior QA engineer. 
Your job is to validate webpages by writing clear, thorough, and structured test cases."""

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

# website = "https://www.flipkart.com/"
website ="https://nriebiz.licindia.in/D2CPM/?site=Li4vRDJDUE0=&lang=null#Login"
# Step 2: Make the messages list

messages = [{"role": "system", "content": system_prompt1},
        {"role": "user", "content": user_prompt1 + website}] # fill this in

# Step 3: Call OpenAI


response = openai.chat.completions.create(
        model = "gpt-6-luna",
        reasoning_effort = "none",
        messages=messages)

import markdown
content = response.choices[0].message.content  

html_body = markdown.markdown(content, extensions=["tables"])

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

with open("test_cases.html", "w", encoding="utf-8") as f:
    f.write(html_page)

from IPython.display import HTML, display
display(HTML(html_page))