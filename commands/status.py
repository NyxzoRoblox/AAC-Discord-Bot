import discord
from discord import app_commands

from data.status_list import status_list

statuses = {}
for status in status_list:
    statuses[status["name"].lower()] = status


def make_embed(status):
    if status["kind"] == "Positive":
        color = discord.Color.green()
    elif status["kind"] == "Negative":
        color = discord.Color.red()
    elif status["kind"] == "Mixed":
        color = discord.Color.orange()
    else:
        color = discord.Color.teal()

    embed = discord.Embed(title=status["name"], url=status["url"], description=status["effect"], color=color)

    embed.add_field(name="Type", value=status["kind"])
    embed.add_field(name="Inflicted by", value="\n".join(status["inflicted_by"]))
    embed.add_field(name="How it lasts", value="\n".join(status["how_it_lasts"]))
    embed.add_field(name="Damage type", value="\n".join(status["damage_types"]))
    embed.add_field(name="Category", value="\n".join(status["categories"]), inline=False)

    # In the wiki's formulas, X is the number of stacks (only shown when the formula uses X).
    if status["stacks"] != "-":
        embed.add_field(name="Stacks", value=status["stacks"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    @bot.tree.command(name="status", description="What an AAC status effect does")
    async def status(interaction: discord.Interaction, name: str):
        if name.lower() not in statuses:
            await interaction.response.send_message("No status effect called " + name, ephemeral=True)
            return
        found = statuses[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    @status.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in statuses.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:  # Discord shows at most 25
                break
        return suggestions
