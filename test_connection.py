#!/usr/bin/env python3
"""Test script to debug oMLX connection"""

from openai import OpenAI
import sys

def test_connection():
    print("Testing oMLX connection...")
    print(f"Endpoint: http://127.0.0.1:8000/v1")
    print(f"API Key: 12345678")
    
    try:
        client = OpenAI(
            api_key="12345678",
            base_url="http://127.0.0.1:8000/v1"
        )
        
        # First, list models
        print("\nTesting /v1/models endpoint...")
        models = client.models.list()
        print(f"Available models: {[m.id for m in models.data]}")
        
        # Then try chat completion with minimal message
        print("\nTesting /v1/chat/completions endpoint...")
        response = client.chat.completions.create(
            model="Qwen3.5-9B-MLX-4bit",
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print(f"Success! Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"\nError: {type(e).__name__}")
        print(f"Message: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    test_connection()
