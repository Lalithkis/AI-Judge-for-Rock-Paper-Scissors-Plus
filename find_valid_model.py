import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

try:
    response = requests.get(
        "https://openrouter.ai/api/v1/models",
        headers={"Authorization": f"Bearer {API_KEY}"}
    )
    data = response.json()['data']
    
    # Prioritize: Google -> Free
    print("--- Recommended Models ---")
    
    candidates = []
    
    # 1. Look for confirmed Gemini Free
    for m in data:
        mid = m['id']
        if 'google' in mid and 'gemini' in mid and 'free' in mid:
            candidates.append(mid)
            
    # 2. Look for Google Free (non-gemini, e.g. Gemma)
    for m in data:
        mid = m['id']
        if 'google' in mid and 'free' in mid and mid not in candidates:
            candidates.append(mid)
            
    # 3. Look for ANY Free
    for m in data:
        mid = m['id']
        if 'free' in mid and mid not in candidates:
             candidates.append(mid)

    for c in candidates[:5]:
        print(c)

except Exception as e:
    print(e)
