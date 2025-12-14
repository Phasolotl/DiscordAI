import discord
from dotenv import load_dotenv
import os
import memory
import asyncio
from llm_client import LLMClient


def main():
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

    load_dotenv()

    intents = discord.Intents.default()
    intents.message_content = True
    client = discord.Client(intents=intents)
    llmclient = LLMClient()

    @client.event
    async def on_ready():
        print(f'{client.user} has connected to Discord!')

    @client.event
    async def on_message(message):
        if message.author == client.user or message.author.bot:
            return

        memory.store_memory(
            channel_id=message.channel.id,
            role="user",
            content=message.content
        )
        context = memory.get_context(message.channel.id)

        if message.channel.id == 1449616121090150494:
            try:
                response_text = await asyncio.wait_for(
                    llmclient.generate(
                        memory_messages=context,
                        current_message=message.content
                    ),
                    timeout=10
                )

                memory.store_memory(
                    channel_id=message.channel.id,
                    role="assistant",
                    content=response_text
                )

            except asyncio.TimeoutError:
                response_text = "Agent is cooling off, have a breather with them please :)"

            for chunk in split_response(response_text):
                try:
                    await message.channel.send(chunk)
                    await asyncio.sleep(0.1)  # brief pause to avoid hitting rate limits
                except discord.HTTPException as e:
                    print(f"Warning: Failed to send a chunk: {e}")

            await message.channel.send(response_text)
            print(f">>[#{message.channel}] {message.author}: {message.content}<<")
            print(f">>[#{message.channel}] Assistant: {response_text} <<")
        else:
            print(f"[#{message.channel}] {message.author}: {message.content}")

    api_key = os.environ.get("DISCORD_API_KEY")
    client.run(api_key)

if __name__ == '__main__':
    main()