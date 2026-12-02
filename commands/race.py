import discord
from discord import app_commands

from data.race_list import race_list

# All races the bot knows, looked up by their name in lowercase.
# (The list of race files is in data/race_list.py.)
races = {}
for race in race_list:
    races[race["name"].lower()] = race


def make_embed(race):
    # Builds the Discord message box for one race.
    embed = discord.Embed(title=race["name"], url=race["url"])

    embed.add_field(name="How to unlock", value=race["how_to_unlock"], inline=False)

    # One section for each racial feature.
    for feature in race["features"]:
        embed.add_field(name=feature["name"], value=feature["effect"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /race command.
    @bot.tree.command(name="race", description="How to unlock an AAC race and what it does")
    async def race(interaction: discord.Interaction, name: str):
        if name.lower() not in races:
            await interaction.response.send_message("No race called " + name, ephemeral=True)
            return
        found = races[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @race.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in races.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
