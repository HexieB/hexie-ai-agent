import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="Caterpillar")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

def main():
    if api_key is None:
        raise RuntimeError ("No API Key Found")
    else:
        print("Hello from Caterpillar!")
    
    response = client.models.generate_content(model ='gemini-2.5-flash', contents = messages)
    
    
    if response.usage_metadata is None:
        raise RuntimeError ("No Usage Metadata present!")
    elif args.verbose is True:
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        print("User prompt:", args.user_prompt ,"\nPrompt tokens:", prompt_tokens, "\nResponse tokens:", response_tokens, "\n", response.text)
    else:    
        print(response.text)

if __name__ == "__main__":
    main()
