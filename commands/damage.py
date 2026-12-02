import discord
from discord import app_commands

from data.ability_list import ability_list

# All damage abilities the bot knows, looked up by their name in lowercase.
# (The list of ability files is in data/ability_list.py.)
abilities = {}
for ability in ability_list:
    abilities[ability["name"].lower()] = ability


def damage_per_hit(ability, stats):
    # The wiki's damage formula: Base x (1 + Stat1 x Scaling1 + Stat2 x Scaling2 + ...)
    # Scaling is in % per stat point, so 2% means 0.02 for every point.
    bonus = 0
    for stat in ability["scaling"]:
        bonus = bonus + stats[stat] * ability["scaling"][stat] / 100
    return round(ability["damage_per_hit"] * (1 + bonus), 1)  # the game rounds to 1 decimal


def make_embed(ability, stats):
    # Builds the Discord message box with the worked-out damage.
    per_hit = damage_per_hit(ability, stats)
    crit = round(per_hit * 1.3, 1)  # base crit damage is 130%

    # Text like "2% STR, 1% DEX" and "STR 50, DEX 20" for the stats this ability uses.
    scaling_text = ""
    stats_text = ""
    for stat in ability["scaling"]:
        scaling_text = scaling_text + str(ability["scaling"][stat]) + "% " + stat + "\n"
        stats_text = stats_text + stat + ": " + str(stats[stat]) + "\n"
    if scaling_text == "":
        scaling_text = "No scaling"
        stats_text = "Not used"

    base_text = str(ability["damage_per_hit"])
    if ability["hits"] > 1:
        base_text = base_text + " x" + str(ability["hits"])
    base_text = base_text + " " + ability["damage_type"]

    embed = discord.Embed(title=ability["name"] + ": damage", url=ability["url"])
    embed.add_field(name="Base damage", value=base_text)
    embed.add_field(name="Scales with", value=scaling_text)
    embed.add_field(name="Your stats", value=stats_text)
    embed.add_field(name="Damage per hit", value=str(per_hit))
    if ability["hits"] > 1:
        total = round(per_hit * ability["hits"], 1)
        embed.add_field(name="Total (" + str(ability["hits"]) + " hits)", value=str(total))
    embed.add_field(name="Crit hit (130%)", value=str(crit))
    embed.add_field(name="Used by", value=", ".join(ability["used_by"]), inline=False)

    embed.set_footer(text="Damage = Base x (1 + Stat x Scaling) · Before enemy defences and buffs · Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /damage command: works out an ability's damage with your stats.
    @bot.tree.command(name="damage", description="Work out how much damage an AAC ability does with your stats")
    @app_commands.describe(ability="Ability name (start typing for suggestions)",
                           strength="Your STR", dexterity="Your DEX", intelligence="Your INT",
                           charisma="Your CHA", faith="Your FTH", luck="Your LCK", constitution="Your CON")
    async def damage(interaction: discord.Interaction, ability: str,
                     strength: int = 0, dexterity: int = 0, intelligence: int = 0, charisma: int = 0,
                     faith: int = 0, luck: int = 0, constitution: int = 0):
        if ability.lower() not in abilities:
            await interaction.response.send_message("No damage ability called " + ability, ephemeral=True)
            return
        stats = {"STR": strength, "DEX": dexterity, "INT": intelligence, "CHA": charisma,
                 "FTH": faith, "LCK": luck, "CON": constitution}
        found = abilities[ability.lower()]
        await interaction.response.send_message(embed=make_embed(found, stats))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @damage.autocomplete("ability")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in abilities.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
