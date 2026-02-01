import os
import random
import re
import os
import random
import re
from openai import OpenAI
from dotenv import load_dotenv
from mock_judge import mock_judge_decision

# Load environment variables
load_dotenv()

# Configuration
# Configuration
API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    print("\n⚠️  SECURITY ALERT: API Key missing.")
    print("Please create a '.env' file based on '.env.example' and add your OPENROUTER_API_KEY.")
    print("This ensures your actual secrets remain private and are not committed to source control.\n")
    exit(1)

# Initialize OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

# Define Model (OpenRouter ID)
MODEL_NAME = "google/gemma-3-27b-it:free" # Validated Google Free Model

# Helper to read prompt files
def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

# Load Prompts
try:
    SYSTEM_PROMPT = read_file("system_prompt.md")
    INSTRUCTION_TEMPLATE = read_file("instruction_prompt.md")
except FileNotFoundError:
    print("❌ Error: Prompt files not found. Ensure system_prompt.md and instruction_prompt.md are in the same directory.")
    exit(1)

# Game State
state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False
}

def get_bot_move(bot_bomb_used):
    options = ["Rock", "Paper", "Scissors"]
    # Bot uses bomb with 10% chance if available
    if not bot_bomb_used and random.random() < 0.10:
        return "Bomb"
    return random.choice(options)

def parse_and_update_state(response_text):
    """
    Parses the strict output from LLM to update game state.
    """
    global state
    
    # Defaults in case of parsing failure
    round_result = "No result"
    user_move_canonical = "Unknown"
    
    # 1. Parse Round Result for Score
    match_result = re.search(r"Round Result:\s*(.+)", response_text, re.IGNORECASE)
    if match_result:
        result_str = match_result.group(1).lower().strip()
        if "user wins" in result_str:
            state["user_score"] += 1
            round_result = "User wins"
        elif "bot wins" in result_str:
            state["bot_score"] += 1
            round_result = "Bot wins"
        elif "draw" in result_str:
            round_result = "Draw"

    # 2. Parse User Move to track Bomb usage
    # We look for "Move Status: VALID" and "User Move: Bomb"
    match_move = re.search(r"User Move:\s*(.+)", response_text, re.IGNORECASE)
    match_status = re.search(r"Move Status:\s*(.+)", response_text, re.IGNORECASE)
    
    if match_move and match_status:
        move_str = match_move.group(1).lower()
        status_str = match_status.group(1).lower().strip()
        
        # If Judge says it's a valid bomb, mark it used
        if "bomb" in move_str and "valid" in status_str:
            state["user_bomb_used"] = True

    return round_result

def play_round():
    print(f"\n--- 🔔 Round {state['round']} ---")
    user_input = input("Your Move (Type anything!): ").strip()
    
    if user_input.lower() in ['quit', 'exit']:
        return False

    # 1. Generate Bot Move
    bot_move = get_bot_move(state["bot_bomb_used"])
    if bot_move == "Bomb":
        state["bot_bomb_used"] = True

    # 2. Construct Prompt
    instruction = INSTRUCTION_TEMPLATE.format(
        round_number=state["round"],
        user_score=state["user_score"],
        bot_score=state["bot_score"],
        user_bomb_used=state["user_bomb_used"],
        bot_bomb_used=state["bot_bomb_used"],
        bot_move=bot_move,
        user_input=user_input
    )

    # 3. Call OpenRouter (via OpenAI Client)
    print("⚖️  The Judge is deliberating...")
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": instruction}
            ],
            extra_headers={
                "HTTP-Referer": "http://localhost:3000",
                "X-Title": "AI Judge RPS"
            }
        )
        response_text = response.choices[0].message.content
    except Exception as e:
        print(f"❌ API Error: {e}")
        print("⚠️  Switching to MOCK JUDGE for testing purposes...")
        response_text = mock_judge_decision(bot_move, user_input, state)

    # 4. Display Result
    print("\n" + "="*40)
    print(response_text.strip())
    print("="*40 + "\n")

    # 5. Update Internal State (Scores & Bomb Tracking)
    parse_and_update_state(response_text)
    
    state["round"] += 1
    return True

def main():
    print("Welcome to **Rock-Paper-Scissors Plus** (with AI Judge)!")
    print("Rules: Rock, Paper, Scissors, and ONE Bomb 💣 per game.")
    print("Talk naturally! The AI will understand you.")
    
    while play_round():
        pass
    
    print("\nGame Over! Final Score:")
    print(f"User: {state['user_score']} - Bot: {state['bot_score']}")

if __name__ == "__main__":
    main()
