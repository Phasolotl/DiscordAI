from dotenv import load_dotenv
import os
from groq import AsyncGroq
from config import SYSTEM_PROMPT


class LLMClient:
    def __init__(self):
        load_dotenv()
        api_key = os.environ.get("GROQ_API_KEY")
        self.client = AsyncGroq(api_key=api_key)

    async def generate(self, memory_messages: list[dict], current_message: str) -> str:
        messages_payload = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *memory_messages,
            {"role": "user", "content": current_message}
        ]

        response = await self.client.chat.completions.create(
            messages=messages_payload,
            model="openai/gpt-oss-120b",
            temperature=0.5,
            max_completion_tokens=1024,
            top_p=1,
            stop=None,
            stream=False,
        )

        return response.choices[0].message.content