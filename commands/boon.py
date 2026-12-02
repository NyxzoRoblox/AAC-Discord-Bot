import discord
from discord import app_commands

from data.boon_list import boon_list

# All boons the bot knows, looked up by their name in lowercase.
# (The list of boon files is in data/boon_list.py.)
boons = {}
for boon in boon_list:
    boons[boon["name"].lower()] = boon


def make_embed(boon):
    # Builds the Discord message box for one boon.
    embed = discord.Embed(title=boon["name"], url=boon["url"], description=boon["effect"])

    embed.add_field(name="Slots", value=boon["slots"])
    embed.add_field(name="Cost (Cealts)", value=boon["cost"])
    embed.add_field(name="How to get it", value=boon["how_to_get"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /boon command.
    @bot.tree.command(name="boon", description="What an AAC boon does and how to get it")
    async def boon(interaction: discord.Interaction, name: str):
        if name.lower() not in boons:
            await interaction.response.send_message("No boon called " + name, ephemeral=True)
            return
        found = boons[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @boon.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in boons.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
