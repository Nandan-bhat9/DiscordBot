import discord
from discord.ext import commands
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env

client = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@client.event
async def on_ready():
    print("The bot is ready!")
    print("-----------------")

@client.command()
async def hello(ctx):
    await ctx.send("Hello, I am a bot")

@client.command()
async def goodbye(ctx):
    await ctx.send("Goodbye, user")

@client.event
async def on_member_join(member):
    jokeurl = "https://jokes-always.p.rapidapi.com/family"

    headers = {
        "x-rapidapi-key": os.getenv("RAPIDAPI_KEY"),
        "x-rapidapi-host": "jokes-always.p.rapidapi.com"
    }

    response = requests.get(jokeurl, headers=headers)

    try:
        joke = json.loads(response.text)["data"]
    except:
        joke = "Couldn't fetch a joke right now!"

    channel = client.get_channel(1367141529965297706)
    await channel.send(f"Welcome {member.mention}!")
    await channel.send(joke)

@client.event
async def on_member_remove(member):
    channel = client.get_channel(1367141529965297706)
    await channel.send(f"Goodbye {member.name}!")

@client.command(pass_context =True)
async def join(ctx):
    if(ctx.author.voice):
        channel=ctx.message.author.voice.channel
        await channel.connect()
    else:
        await ctx.send("You are not in voice channel!!")

@client.command(pass_contex=True)
async def leave(ctx):
    if (ctx.voice_client):
        await ctx.guild.voice_client.disconnect()
        await ctx.send("I left the voice channel")
    else:
        await ctx.send("I am not in a voice channel")


@client.command()
async def play(ctx, *, filename: str):
    if ctx.author.voice:
        voice_channel = ctx.author.voice.channel
        vc = ctx.guild.voice_client

        if not vc:
            vc = await voice_channel.connect()

        file_path = os.path.join("C:\\Users\\Lenovo\\Music", filename)

        if os.path.isfile(file_path):
            if not vc.is_playing():
                vc.play(discord.FFmpegPCMAudio(executable="ffmpeg", source=r"C:\Users\Lenovo\Desktop\APK files\PythonProject\DiscordBot\blinding lights.mp3"))
                await ctx.send(f"🎶 Now playing: `{filename}`")
            else:
                await ctx.send("❌ I'm already playing something!")
        else:
            await ctx.send(f"❌ File not found: `{filename}`")
    else:
        await ctx.send("❌ You must be in a voice channel!")


client.run(os.getenv("DISCORD_BOT_TOKEN"))