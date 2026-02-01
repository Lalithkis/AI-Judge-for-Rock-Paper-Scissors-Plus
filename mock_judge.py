def mock_judge_decision(bot_move, user_input, state):
    """
    Fallback deterministic logic ONLY for when API fails.
    Simulates the AI Judge's output format.
    """
    user_move = "Unclear"
    u = user_input.lower()
    
    if "rock" in u or "stone" in u: user_move = "Rock"
    elif "paper" in u: user_move = "Paper"
    elif "scissor" in u: user_move = "Scissors"
    elif "bomb" in u: user_move = "Bomb"

    status = "VALID"
    explanation = "Mock Judge Decision (API Failed)."
    
    # Bomb Logic
    if user_move == "Bomb":
        if state["user_bomb_used"]:
            status = "INVALID"
            explanation = "You already used your bomb!"
        else:
            status = "VALID"
            explanation = "BOOM! Bomb destroys everything."

    # Winner Logic
    result = "No result"
    if status == "VALID":
        if user_move == bot_move:
            result = "Draw"
            explanation += " It's a tie."
        elif user_move == "Bomb":
            if bot_move == "Bomb": result = "Draw"
            else: result = "User wins"
        elif bot_move == "Bomb":
            result = "Bot wins"
            explanation += " Bot bombed you."
        elif (user_move == "Rock" and bot_move == "Scissors") or \
             (user_move == "Scissors" and bot_move == "Paper") or \
             (user_move == "Paper" and bot_move == "Rock"):
            result = "User wins"
            explanation += f" {user_move} beats {bot_move}."
        else:
            result = "Bot wins"
            explanation += f" {bot_move} beats {user_move}."
    else:
        if status == "INVALID":
            result = "Bot wins" # Penalty
            
    # Calculate scores for display (actual state update happens in main loop parser)
    u_score = state["user_score"] + (1 if "User" in result else 0)
    b_score = state["bot_score"] + (1 if "Bot" in result else 0)

    return f"""
Round: {state['round']}
User Move: {user_move}
Bot Move: {bot_move}
Move Status: {status}
Round Result: {result}

Explanation:
[MOCK MODE] {explanation}

Current Score:
User: {u_score}
Bot: {b_score}
"""
