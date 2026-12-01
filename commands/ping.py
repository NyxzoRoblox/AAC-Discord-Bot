import discord


async def setup(bot):
    # The /ping command: replies so you know the bot is online.
    @bot.tree.command(name="ping", description="Check that the bot is online")
    async def ping(interaction: discord.Interaction):
        await interaction.response.send_message("Pong! The bot is online.")
