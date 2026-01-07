import discord

TOKEN = "ここに君のトークンを入れてね"
client = discord.Client(intents=discord.Intents.all())

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')

@client.event
async def on_message(message):

    if message.content == "TRIGGER":
        await message.channel.send("")

client.run(TOKEN)
