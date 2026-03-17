#!/usr/bin/env python3
"""Test that exactly matches main.py structure"""

from openai import OpenAI
import os
import subprocess

def main():
    # Use local LLM with OpenAPI compatible interface
    # Some local servers require a valid-looking API key format
    client = OpenAI(
        # api_key=os.getenv("LOCAL_API_KEY", "sk-1234567890abcdefghijklmnopqrstuvwxyz"),
        api_key = "12345678",
        base_url="http://127.0.0.1:8000/v1"
    )
    
    print("Client created successfully")
    print(f"Base URL: {client.base_url}")
    print(f"API Key: {client.api_key}")
    
    # Test with a simple message (no Agent.md/SKILL.md files)
    messages = [{"role": "user", "content": "Say hello"}]
    
    print("\nSending request...")
    try:
        response = client.chat.completions.create(
            model="Qwen3.5-9B-MLX-4bit",
            messages=messages
        )
        print(f"Success! Response: {response.choices[0].message.content[:100]}")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
