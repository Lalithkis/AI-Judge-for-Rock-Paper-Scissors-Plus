# AI Judge for Rock-Paper-Scissors Plus 🤖⚖️

An AI-powered Rock-Paper-Scissors game where **Prompt Engineering** does the heavy lifting.
Instead of hardcoded game logic, an LLM (via OpenRouter) acts as the Judge: interpreting intent, enforcing rules, and deciding the winner.

## 🌟 Philosophy
This project demonstrates **Prompt-First Design**:
- **Interpretation**: The AI understands slang ("throw a rock at him") or context.
- **Logic**: The standard for winning/losing and the special "Bomb" rule are encoded in the System Prompt, not Python `if-else` chains.
- **Explicability**: The AI explains *why* a move won or was invalid.

## 🛡️ Security & Setup
**IMPORTANT**: This project follows strict security best practices. Real API keys are **NEVER** stored in the code or git repository.

1. **Clone the repository**:
   ```bash
   git clone <repo_url>
   cd ai_judge_rps
   ```

2. **Install Dependencies**:
   ```bash
   pip install openai python-dotenv
   ```

3. **Configure API Key**:
   - Copy the example environment file:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and paste your actual OpenRouter API Key:
     ```env
     OPENROUTER_API_KEY=sk-or-your-actual-secret-key
     ```
   *Note: `.env` is listed in `.gitignore` to prevent accidental commits.*

4. **Run the Game**:
   ```bash
   python ai_judge.py
   ```

## 📂 Project Structure
- `ai_judge.py`: Validates environment, manages game loop, and handles API fallback.
- `mock_judge.py`: A deterministic fallback judge (used for testing if API is unreachable).
- `system_prompt.md`: The brain. Defines the persona, rules, and output format.
- `instruction_prompt.md`: The round-specific context injected into the prompt.
- `.env.example`: Template for environment variables.

## 🧠 Features
- **Smart Fallback**: If the API is down or the key is invalid, the system automatically switches to a local "Mock Judge" so the game is always playable.
- **Strict Formatting**: Python parses structured LLM output to track score.
- **Bomb Mechanic**: A special one-time use move tracked across the game session.

## 🛠️ Tech Stack
- **Python**: Core logic and state management.
- **OpenRouter / Gemini**: Intelligent decision making.
- **Dotenv**: Secure environment variable management.
