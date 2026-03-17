from openai import OpenAI
import os
import subprocess
from datetime import datetime

def main():
    # Connect to local oMLX server
    client = OpenAI(
        api_key="12345678",
        base_url="http://127.0.0.1:8000/v1",
        timeout=60.0,  # 60 second timeout
        max_retries=2
    )
    
    # Load agent configuration files (create empty ones if they don't exist)
    try:
        agentmd = open("Agent.md", "r").read()
    except FileNotFoundError:
        agentmd = "You are a helpful AI assistant."
    
    try:
        skillmd = open("SKILL.md", "r").read()
    except FileNotFoundError:
        skillmd = ""
    
    messages = [{"role": "system", "content": agentmd + skillmd}]
    
    # Open history log file
    log_file = "history.log"

    while True:
        user_input = input("\nUser: ")
        
        # Exit command
        if user_input.strip() == '/exit':
            print("\nExiting...")
            break
        
        # Log user input
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] User: {user_input}\n")
        
        messages.append({"role": "user", "content": user_input})

        while True:
            try:
                response = client.chat.completions.create(
                    model="Qwen3.5-9B-MLX-4bit",
                    messages=messages,
                    timeout=60
                )
            except Exception as e:
                print(f"\n\033[31mError communicating with LLM: {e}\033[0m")
                print(f"Error type: {type(e).__name__}")
                break
            
            reply = response.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})
            print(f"\033[32m Assistant: {reply}\n\033[0m")
            
            # Log assistant response
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Assistant: {reply}\n")

            # Check if there's an action to execute
            if "Action:" not in reply:
                # No action needed, LLM is done
                break
            
            # Extract and execute the action
            cmd = reply.strip().split("Action:")[1].strip() if "Action:" in reply else None
            if cmd:
                action = reply.strip().split("Action:")[1].strip()
                print(f"\033[34m Executing action: {action}\n\033[0m")
                # Here you would implement the logic to execute the action
                # For demonstration, we just print it out
                cmd_result = subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout
                print(f"\033[33m Action result: {cmd_result}\n\033[0m")
                
                # Log action result
                with open(log_file, "a", encoding="utf-8") as f:
                    f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Action: {action}\n")
                    f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Result: {cmd_result}\n")
                
                messages.append({"role": "system", "content": f"Action result: {cmd_result}"})

if __name__ == "__main__":
    main()
