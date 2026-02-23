import requests
import time
import sys
import os

def test_claw():
    print("Testing Clawdbot Integration...")
    url = "http://localhost:5001/ask"
    task = "Analisar logs de vendas do iFood"
    payload = {"instruction": f"[CLAWDBOT_TASK] {task}"}
    
    try:
        # 1. Send Task
        print(f"📤 Sending task: {task}")
        response = requests.post(url, json=payload)
        print(f"📥 Response: {response.json()}")
        
        # 2. Check Inbox File
        inbox_path = os.path.join(os.getcwd(), 'KamilaUnified', 'Interface', 'CLAW_INBOX.md')
        if os.path.exists(inbox_path):
            with open(inbox_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if task in content:
                print("✅ Success! Task found in CLAW_INBOX.md")
                print("📄 File Content Preview:")
                print(content[-100:])
            else:
                print("❌ Task NOT found in file.")
        else:
            print(f"❌ File {inbox_path} does not exist.")
            
    except Exception as e:
        print(f"❌ Failed: {e}")

if __name__ == "__main__":
    test_claw()
