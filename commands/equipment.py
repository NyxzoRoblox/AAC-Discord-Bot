import discord
from discord import app_commands

from data.equipment_list import equipment_list

# All equipment the bot knows, looked up by its name in lowercase.
# (The list of equipment files is in data/equipment_list.py.)
all_equipment = {}
for equipment in equipment_list:
    all_equipment[equipment["name"].lower()] = equipment


def ability_text(ability):
    # One ability as a few short lines (like in /class).
    text = "\n".join(ability["stats"])
    if ability["effects"] != ["-"]:
        text = text + "\nEffects: " + ", ".join(ability["effects"])
    return text[:1024]  # Discord allows 1024 letters per section


def make_embed(equipment):
    # Builds the Discord message box for one piece of equipment.
    embed = discord.Embed(title=equipment["name"], url=equipment["url"])

    embed.add_field(name="Type", value="\n".join(equipment["categories"]))
    embed.add_field(name="Sell price", value=equipment["sell_price"])
    embed.add_field(name="Stats", value="\n".join(equipment["stats"]))
    embed.add_field(name="How to get it", value="\n".join(equipment["obtaining"]), inline=False)

    # One section for each ability.
    for ability in equipment["abilities"]:
        embed.add_field(name="Ability: " + ability["name"], value=ability_text(ability), inline=False)

    # One section for each passive.
    for passive in equipment["passives"]:
        embed.add_field(name="Passive: " + passive["name"], value=passive["effect"][:1024], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /equipment command.
    @bot.tree.command(name="equipment", description="Stats of an AAC weapon, armour piece or charm")
    async def equipment(interaction: discord.Interaction, name: str):
        if name.lower() not in all_equipment:
            await interaction.response.send_message("No equipment called " + name, ephemeral=True)
            return
        found = all_equipment[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @equipment.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in all_equipment.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
