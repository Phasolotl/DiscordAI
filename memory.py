import discord
from config import MAX_CONTEXT_MESSAGES

channel_memory = {}

def store_memory(channel_id, role, content):
    if not channel_id in channel_memory:
        channel_memory[channel_id] = []
    channel_memory[channel_id].append({"role": role, "content": content})

    # memory exceeds max_context_message
    while len(channel_memory[channel_id]) > MAX_CONTEXT_MESSAGES:
        channel_memory[channel_id].pop(0)

def get_context(channel_id):
    if not channel_id in channel_memory:
        return []

    return channel_memory[channel_id]
