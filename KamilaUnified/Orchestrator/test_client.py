import requests
import time
import sys

def test_bridge():
    url = "http://localhost:5001/ask"
    payload = {"instruction": "Open Notepad"}
    
    print(f"Testing Bridge at {url}...")
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print("✅ Success! Response:")
            print(response.json())
        else:
            print(f"❌ Failed with status code {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"❌ Connection Failed: {e}")

if __name__ == "__main__":
    # Wait a bit for the server to start if running immediately after launch
    time.sleep(2) 
    test_bridge()
