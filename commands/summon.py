import discord
from discord import app_commands

from data.summon_list import summon_list

# All summons the bot knows, looked up by their name in lowercase.
# (The list of summon files is in data/summon_list.py.)
summons = {}
for summon in summon_list:
    summons[summon["name"].lower()] = summon


def ability_text(ability):
    # One ability as a few short lines (same as in /class).
    text = "Energy: " + ability["cost"] + " | Cooldown: " + ability["cooldown"]
    text = text + "\nTarget: " + ability["target"]
    if ability["damage"] != "-":
        text = text + "\nDamage: " + ability["damage"]
        if ability["scaling"] != "-":
            text = text + " (" + ability["scaling"] + ")"
    if ability["effects"] != "-":
        text = text + "\nEffects: " + ability["effects"]
    if ability["other"] != ["-"]:
        text = text + "\n" + "\n".join(ability["other"])
    return text[:1024]  # Discord allows 1024 letters per section


def make_embed(summon):
    # Builds the Discord message box for one summon.
    embed = discord.Embed(title=summon["name"], url=summon["url"])

    embed.add_field(name="HP", value=summon["hp"])
    embed.add_field(name="Type", value=summon["type"])
    embed.add_field(name="Initiative", value=summon["initiative"])
    embed.add_field(name="Dodge", value=summon["dodge_chance"])
    embed.add_field(name="Block", value=summon["block_chance"])
    embed.add_field(name="Crit (chance / damage)", value=summon["crit_chance"] + " / " + summon["crit_damage"])
    embed.add_field(name="Energy gain", value=summon["energy_gain"])
    if summon["passive"] != "-":
        embed.add_field(name="Passive", value=summon["passive"], inline=False)

    # One section for each ability.
    for ability in summon["abilities"]:
        embed.add_field(name=ability["name"], value=ability_text(ability), inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /summon command.
    @bot.tree.command(name="summon", description="Stats and abilities of an AAC summon")
    async def summon(interaction: discord.Interaction, name: str):
        if name.lower() not in summons:
            await interaction.response.send_message("No summon called " + name, ephemeral=True)
            return
        found = summons[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @summon.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in summons.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
