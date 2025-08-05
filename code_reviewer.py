import os
from openai import OpenAI
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# No need to pass API key manually — it will read from env
client = OpenAI()
def review_code(code: str, language: str = "Python") -> str:
    """Review code and suggest improvements."""
    if not code.strip():
        return "Error: Empty code provided."

    try:
        prompt = f"Review the following {language} code and suggest improvements with examples:\n\n{code}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error reviewing code: {str(e)}"

# Test it
if __name__ == "__main__":
    code_snippet = """
def add(x, y):
    return x + y
"""
    print("Code Review:")
    print(review_code(code_snippet, language="Python"))