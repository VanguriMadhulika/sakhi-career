
# Simple canned-response confidence coach
import random

TEMPLATES = [
    "You can describe your career break positively: 'I took time to focus on family, and now I'm ready to bring fresh energy and updated skills.'",
    "Practice this elevator pitch: 'I have X years experience in [role]. During my break, I updated my skills in [skill] and I am enthusiastic to return.'",
    "Focus on your transferable skills: communication, leadership, organization — these are valuable.",
    "Start with small projects or freelance tasks to rebuild confidence and a recent portfolio.",
]

def get_coach_response(user_message: str) -> str:
    um = user_message.lower()
    if 'gap' in um or 'explain' in um or 'break' in um:
        return TEMPLATES[0]
    if 'interview' in um or 'question' in um:
        return TEMPLATES[1]
    if 'confidence' in um or 'nervous' in um:
        return TEMPLATES[2]
    return random.choice(TEMPLATES)
