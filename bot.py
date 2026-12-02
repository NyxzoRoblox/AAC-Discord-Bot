# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["discord.py", "python-dotenv"]
# ///

import os
import sys

import discord
from discord.ext import commands
from dotenv import load_dotenv

sys.dont_write_bytecode = True  
load_dotenv()  

bot = commands.Bot(command_prefix=commands.when_mentioned, intents=discord.Intents.default())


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
    await bot.load_extension("commands.trivia")
    await bot.tree.sync()
    print("Commands loaded")


@bot.event
async def on_ready():
    print("Logged in as", bot.user)


bot.run(os.getenv("DISCORD_TOKEN"))
