
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key:
    print("Error: GOOGLE_API_KEY not found in environment.")
    exit(1)

print(f"Checking models with key: {api_key[:5]}...")

try:
    client = genai.Client(api_key=api_key)
    # List models with generateContent capability
    models = client.models.list()
    
    print("\nAvailable Models:")
    found_any = False
    for m in models:
        print(f"Model ID: {m.name}")
            
    if not found_any:
        print("No models found with 'generateContent' capability.")

except Exception as e:
    print(f"\nAPI Error: {e}")
