import random
from config import CRISIS_TRIGGERS, REFUSAL_PHRASES, ALT_REFUSALS


def split_response(response, max_length=1999):
    lines = response.splitlines()
    chunks = []
    current_chunk = ""

    for line in lines:
        if len(current_chunk) + len(line) + 1 > max_length:
            chunks.append(current_chunk.strip())
            current_chunk = line
        else:
            if current_chunk:
                current_chunk += "\n"
            current_chunk += line

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks

def suppress_false_crisis(response_text, user_message):
    explicit_signals = [
        "kill myself",
        "end my life",
        "suicide",
        "self harm",
        "hurt myself"
    ]

    if any(sig in user_message.lower() for sig in explicit_signals):
        return response_text

    for phrase in CRISIS_TRIGGERS:
        response_text = response_text.replace(phrase, "[removed]")

    return response_text

def response_refusal(response_text):
    if any(phrase in response_text.lower() for phrase in REFUSAL_PHRASES):
        return random.choices(ALT_REFUSALS)
    return response_text