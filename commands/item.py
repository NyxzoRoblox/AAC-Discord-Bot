import discord
from discord import app_commands

from data.item_list import item_list

items = {}
for item in item_list:
    items[item["name"].lower()] = item


def make_embed(item):
    first_category = item["categories"][0]

    if item["kind"] == "Positive":
        color = discord.Color.green()
    elif item["kind"] == "Negative":
        color = discord.Color.red()
    elif item["kind"] == "Mixed":
        color = discord.Color.orange()
    elif first_category == "Material":
        color = discord.Color.light_grey()
    elif first_category == "Soul":
        color = discord.Color.purple()
    elif first_category == "Exclusive Item":
        color = discord.Color.gold()
    else:
        color = discord.Color.teal()

    embed = discord.Embed(title=item["name"], url=item["url"], color=color)

    embed.add_field(name="Type", value="\n".join(item["categories"]))
    embed.add_field(name="Found in", value="\n".join(item["found_in"]))
    if item["usable_at_camp"] != "-":
        embed.add_field(name="Usable at camp", value=item["usable_at_camp"])

    embed.add_field(name="How to get it", value="\n".join(item["obtaining"]), inline=False)
    embed.add_field(name="Crafting recipe", value="\n".join(item["crafting_recipe"]), inline=False)

    # These only show when the item has them ("-" means it doesn't).
    if item["effects"] != ["-"]:
        embed.add_field(name="Effects (" + item["kind"] + ")", value="\n".join(item["effects"]), inline=False)
    if item["used_for"] != ["-"]:
        embed.add_field(name="Used for", value="\n".join(item["used_for"]), inline=False)
    if item["encounter"] != "-":
        embed.add_field(name="Encounter", value=item["encounter"], inline=False)
    if item["note"] != "-":
        embed.add_field(name="Note", value=item["note"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    @bot.tree.command(name="item", description="Where to find an AAC item and what it's for")
    async def item(interaction: discord.Interaction, name: str):
        if name.lower() not in items:
            await interaction.response.send_message("No item called " + name, ephemeral=True)
            return
        found = items[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    @item.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in items.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:  # Discord shows at most 25
                break
        return suggestions
