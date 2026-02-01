import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
print(f"Checking API Key: {API_KEY[:5]}... (length: {len(API_KEY) if API_KEY else 0})")

if not API_KEY:
    print("❌ API Key missing")
    exit()

try:
    response = requests.get(
        "https://openrouter.ai/api/v1/models",
        headers={"Authorization": f"Bearer {API_KEY}"}
    )
    
    if response.status_code == 200:
        data = response.json()
        print("\n✅ API Connection Successful!")
        print(f"Available Models Count: {len(data['data'])}")
        
        # Filter for Google models that look free or standard
        print("\n--- Google Models Available ---")
        google_models = [m['id'] for m in data['data'] if 'google' in m['id'].lower()]
        for m in sorted(google_models)[:10]: # Print first 10
            print(f"- {m}")

        print("\n--- Free Models Available (containing ':free') ---")
        free_models = [m['id'] for m in data['data'] if ':free' in m['id'].lower()]
        for m in sorted(free_models)[:10]:
            print(f"- {m}")
            
    else:
        print(f"\n❌ API Error: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"\n❌ Connection Error: {e}")
