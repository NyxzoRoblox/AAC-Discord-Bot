import discord
from discord import app_commands

from data.achievement_list import achievement_list

# All achievements the bot knows, looked up by their name in lowercase.
# (The list of achievement files is in data/achievement_list.py.)
achievements = {}
for achievement in achievement_list:
    achievements[achievement["name"].lower()] = achievement


def make_embed(achievement):
    # Builds the Discord message box for one achievement.
    embed = discord.Embed(title=achievement["name"], url=achievement["url"], description=achievement["description"])

    embed.add_field(name="How to get it", value=achievement["requirements"], inline=False)
    embed.add_field(name="Area", value=achievement["area"])
    embed.add_field(name="Reward", value=achievement["reward"])

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /achievement command.
    @bot.tree.command(name="achievement", description="How to get an AAC achievement and its reward")
    async def achievement(interaction: discord.Interaction, name: str):
        if name.lower() not in achievements:
            await interaction.response.send_message("No achievement called " + name, ephemeral=True)
            return
        found = achievements[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @achievement.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in achievements.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
