# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["discord.py>=2.4"]
# ///
"""Start the AAC Discord bot:  uv run bot.py
(the block above tells uv which Python and packages to use, so no other setup files are needed)"""
from __future__ import annotations

import logging
import os
from pathlib import Path

import discord
from discord.ext import commands

log = logging.getLogger("aac_bot")


def read_env(path: Path = Path(__file__).with_name(".env")):
    """Load KEY=value lines from .env into the environment (the file is git-ignored)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


class AACBot(commands.Bot):
    def __init__(self, guild_id: int | None = None):
        # slash commands need no privileged intents
        super().__init__(command_prefix=commands.when_mentioned, intents=discord.Intents.default())
        self.guild_id = guild_id

    async def setup_hook(self):
        if self.guild_id:
            # a test server gets new commands instantly; global sync can take up to an hour
            guild = discord.Object(id=self.guild_id)
            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
        else:
            synced = await self.tree.sync()
        log.info("Synced %d slash command(s)", len(synced))

    async def on_ready(self):
        log.info("Logged in as %s (id %s) in %d server(s)", self.user, self.user.id, len(self.guilds))


def make_bot(guild_id: int | None = None) -> AACBot:
    bot = AACBot(guild_id)

    @bot.tree.command(name="ping", description="Check that the bot is online")
    async def ping(interaction: discord.Interaction):
        await interaction.response.send_message(f"Pong! The bot is online ({round(bot.latency * 1000)} ms).")

    return bot


def main():
    read_env()
    token = os.environ.get("DISCORD_TOKEN")
    if not token or token == "paste-your-bot-token-here":
        raise SystemExit("DISCORD_TOKEN is missing. Copy .env.example to .env and paste your bot token in it.")
    guild_id = os.environ.get("GUILD_ID")
    make_bot(int(guild_id) if guild_id else None).run(token, root_logger=True)


if __name__ == "__main__":
    main()
