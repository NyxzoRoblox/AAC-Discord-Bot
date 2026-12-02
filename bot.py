# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["discord.py", "python-dotenv"]
# ///
# The lines above tell uv which Python and packages the bot needs.
# Start the bot with:  uv run bot.py

import os
import sys

import discord
from discord.ext import commands
from dotenv import load_dotenv

sys.dont_write_bytecode = True  # stops Python making __pycache__ folders
load_dotenv()  # reads the bot token from the .env file

# Create the bot. It only uses slash commands like /ping.
bot = commands.Bot(command_prefix=commands.when_mentioned, intents=discord.Intents.default())


# Runs once when the bot starts: load the commands and send them to Discord.
@bot.event
async def setup_hook():
    await bot.load_extension("commands.ping")
    await bot.load_extension("commands.enemy")
    await bot.load_extension("commands.status")
    await bot.load_extension("commands.item")
    await bot.load_extension("commands.classes")
    await bot.load_extension("commands.equipment")
    await bot.load_extension("commands.race")
    await bot.load_extension("commands.achievement")
    await bot.load_extension("commands.encounter")
    await bot.load_extension("commands.boon")
    await bot.load_extension("commands.summon")
    await bot.load_extension("commands.modifier")
    await bot.load_extension("commands.shop")
    await bot.load_extension("commands.patch")
    await bot.load_extension("commands.wiki")
    await bot.load_extension("commands.damage")
    await bot.tree.sync()
    print("Commands loaded")


# Runs when the bot is online.
@bot.event
async def on_ready():
    print("Logged in as", bot.user)


# Start the bot with the token from .env.
bot.run(os.getenv("DISCORD_TOKEN"))
