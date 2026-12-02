import discord
from discord import app_commands

from data.enemy_list import enemy_list

# All enemies the bot knows, looked up by their name in lowercase.
# (The list of enemy files is in data/enemy_list.py.)
enemies = {}
for enemy in enemy_list:
    enemies[enemy["name"].lower()] = enemy

# How many players each party size has.
party_sizes = {"duo": 2, "trio": 3, "quad": 4, "squad": 5}


def party_hp(solo_hp, players, extra):
    # Works out HP for a bigger party.
    # Every player after the first adds "extra" HP (0.40 = 40%).
    # solo_hp can be one number "90" or a range "15-19".
    results = []
    for number in solo_hp.split("-"):
        hp = float(number) * (1 + extra * (players - 1))
        results.append(str(round(hp)))
    return "~" + "-".join(results)  # "~" means calculated, not from the wiki


def solo_chance(chance):
    # Shows dodge or block chance, plus the solo value.
    # Solo play lowers it by 5% or to 2/3 of it, whichever is lower.
    if chance == "?" or chance == "???":
        return "Unknown"
    if not chance.endswith("%"):
        return chance  # text like "Cannot Dodge"

    number = float(chance.replace("%", ""))
    solo = min(number - 5, number * 2 / 3)
    if solo < 0:
        solo = 0
    solo = round(solo, 1)
    if solo == int(solo):
        solo = int(solo)  # show "5" instead of "5.0"
    return chance + " (solo: " + str(solo) + "%)"


def make_embed(enemy):
    # Builds the Discord message box for one enemy.
    role = enemy["roles"][0]["role"]

    # Colour: blue for normal enemies, yellow for trainers, purple for event/special,
    # orange for mini-bosses and other enemies, red for everything else (bosses).
    if role == "Normal Enemy":
        color = discord.Color.blue()
    elif role == "Trainer":
        color = discord.Color.yellow()
    elif role == "Event / Special Enemy":
        color = discord.Color.purple()
    elif role == "Other Enemy":
        color = discord.Color.orange()
    elif "Mini" in role:
        color = discord.Color.orange()
    else:
        color = discord.Color.red()

    embed = discord.Embed(title=enemy["name"], url=enemy["url"], color=color)

    # HP: normal enemies get 40% more per extra player, everything else 70%.
    if role == "Normal Enemy":
        extra = 0.40
    else:
        extra = 0.70

    solo_hp = enemy["hp"]["solo"]
    hp_text = "Solo: " + solo_hp + "\n"
    for size in party_sizes:
        hp = enemy["hp"][size]
        if hp == "?" and solo_hp != "?":
            hp = party_hp(solo_hp, party_sizes[size], extra)
        hp_text = hp_text + size.title() + ": " + hp + "\n"

    embed.add_field(name="HP", value=hp_text)
    embed.add_field(name="Role", value=role)
    embed.add_field(name="Location", value=enemy["location"])
    embed.add_field(name="Initiative", value=enemy["initiative"])
    embed.add_field(name="Dodge", value=solo_chance(enemy["dodge_chance"]))
    embed.add_field(name="Block", value=solo_chance(enemy["block_chance"]))
    embed.add_field(name="Type", value=enemy["enemy_type"])
    embed.add_field(name="Crit (chance / damage)", value=enemy["crit_chance"] + " / " + enemy["crit_damage"])
    embed.add_field(name="Energy gain", value=enemy["energy_gain"])
    embed.add_field(name="Drops", value="\n".join(enemy["drops"]), inline=False)

    # One section for each passive (always-on ability).
    for passive in enemy["passives"]:
        embed.add_field(name="Passive: " + passive["name"], value=passive["description"], inline=False)

    # One section for each move.
    for move in enemy["moves"]:
        text = "Damage: " + move.get("damage", "-") + " " + move.get("type", "")
        text = text + "\nTarget: " + move["target"]
        text = text + "\nEnergy: " + move["energy"] + " | Cooldown: " + move["cooldown"]
        if "effects" in move:
            text = text + "\nEffects: " + move["effects"].replace("\n", ", ")
        embed.add_field(name="Move: " + move["name"], value=text, inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /enemy command.
    @bot.tree.command(name="enemy", description="Stats and moves of an AAC enemy or boss")
    async def enemy(interaction: discord.Interaction, name: str):
        if name.lower() not in enemies:
            await interaction.response.send_message("No enemy called " + name, ephemeral=True)
            return
        found = enemies[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @enemy.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in enemies.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
