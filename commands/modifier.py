import discord
from discord import app_commands

from data.modifier_list import modifier_list

modifiers = {}
for modifier in modifier_list:
    modifiers[modifier["name"].lower()] = modifier


def make_embed(modifier):
    embed = discord.Embed(title=modifier["name"], url=modifier["url"], description=modifier["description"])

    embed.add_field(name="Cealt gain", value=modifier["cealt_gain"])
    embed.add_field(name="XP gain", value=modifier["xp_gain"])
    embed.add_field(name="Notes", value=modifier["notes"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    @bot.tree.command(name="modifier", description="What an AAC game modifier does")
    async def modifier(interaction: discord.Interaction, name: str):
        if name.lower() not in modifiers:
            await interaction.response.send_message("No game modifier called " + name, ephemeral=True)
            return
        found = modifiers[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    @modifier.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in modifiers.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:  # Discord shows at most 25
                break
        return suggestions
