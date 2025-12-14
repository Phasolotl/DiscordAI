import discord
from dotenv import load_dotenv
import os
import memory
import asyncio
from llm_client import LLMClient


def main():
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
                    timeout=20
                )

                memory.store_memory(
                    channel_id=message.channel.id,
                    role="assistant",
                    content=response_text
                )

            except asyncio.TimeoutError:
                response_text = "Agent is cooling off, have a breather with them please :)"

            await message.channel.send(response_text)
            print(f">>[#{message.channel}] {message.author}: {message.content}<<")
            print(f">>[#{message.channel}] Assistant: {response_text} <<")
        else:
            print(f"[#{message.channel}] {message.author}: {message.content}")

    api_key = os.environ.get("DISCORD_API_KEY")
    client.run(api_key)

if __name__ == '__main__':
    main()