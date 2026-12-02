import discord
from discord import app_commands

from data.class_list import class_list

# All classes and subclasses the bot knows, looked up by their name in lowercase.
# (The list of class files is in data/class_list.py.)
classes = {}
for player_class in class_list:
    classes[player_class["name"].lower()] = player_class


def ability_text(ability):
    # One ability as a few short lines.
    text = ability["level"] + " | Energy: " + ability["cost"] + " | Cooldown: " + ability["cooldown"]
    text = text + "\nTarget: " + ability["target"]
    if ability["damage"] != "-":
        text = text + "\nDamage: " + ability["damage"]
        if ability["scaling"] != "-":
            text = text + " (" + ability["scaling"] + ")"
    if ability["effects"] != "-":
        text = text + "\nEffects: " + ability["effects"]
    if ability["other"] != ["-"]:
        text = text + "\n" + "\n".join(ability["other"])
    if ability["description"] != "-":
        text = text + "\n*" + ability["description"] + "*"
    return text[:1024]  # Discord allows 1024 letters per section


def make_embeds(player_class):
    # Builds the Discord message boxes for one class.
    # Big classes have lots of abilities, so they can need more than one box.

    embed = discord.Embed(title=player_class["name"], url=player_class["url"])

    embed.add_field(name="Type", value=player_class["kind"])
    embed.add_field(name="Main stats", value=player_class["main_stats"])
    embed.add_field(name="Starter weapon", value=player_class["starter_weapon"])
    if player_class["kind"] == "Class":
        embed.add_field(name="Subclasses", value="\n".join(player_class["subclasses"]))
    else:
        embed.add_field(name="Base class", value=player_class["base_class"])
        embed.add_field(name="Trainer", value=player_class["trainer"])

    # One section for each ability. When a box is full, start a new one.
    embeds = [embed]
    for ability in player_class["abilities"]:
        box = embeds[-1]
        if len(box.fields) == 25 or len(box) > 4500:
            box = discord.Embed(title=player_class["name"] + " (more abilities)", url=player_class["url"])
            embeds.append(box)
        box.add_field(name=ability["name"], value=ability_text(ability), inline=False)

    if player_class["abilities"] == []:
        embed.add_field(name="Abilities", value="Can use abilities from every class.", inline=False)

    embeds[-1].set_footer(text="Source: AAC Wiki")
    return embeds


async def setup(bot):
    # The /class command.
    @bot.tree.command(name="class", description="Stats and abilities of an AAC class or subclass")
    async def class_command(interaction: discord.Interaction, name: str):
        if name.lower() not in classes:
            await interaction.response.send_message("No class called " + name, ephemeral=True)
            return
        found = classes[name.lower()]
        embeds = make_embeds(found)
        await interaction.response.send_message(embed=embeds[0])
        for embed in embeds[1:]:
            await interaction.followup.send(embed=embed)

    # Name suggestions while the user is typing (Discord shows at most 25).
    @class_command.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in classes.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
