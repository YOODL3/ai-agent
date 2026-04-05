import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

try:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
except:
    raise Exception("Failed to load environment variables. Please ensure .env file is present and contains GEMINI_API_KEY.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Generate content using Gemini API.")
parser.add_argument("prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages
)

generate_content = response.text
usage = response.usage_metadata

if args.verbose:
    print(f"User prompt: {args.prompt}")
    print(f"Prompt tokens: {usage.prompt_token_count}")
    print(f"Response tokens: {usage.candidates_token_count}")

print(generate_content)


def main():
    print("Hello from ai-agent!")


if __name__ == "__main__":
    main()
