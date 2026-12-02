import discord
from discord import app_commands

from data.shop_list import shop_list

# All shops the bot knows, looked up by their name in lowercase.
# (The list of shop files is in data/shop_list.py.)
shops = {}
for shop in shop_list:
    shops[shop["name"].lower()] = shop


def make_embed(shop):
    # Builds the Discord message box for one shop.
    # The list of items goes at the top (it can be long, the top has room for 4096 letters).
    text = "**Can sell:**\n" + "\n".join(shop["stock"])

    embed = discord.Embed(title=shop["name"], url=shop["url"], description=text)

    embed.add_field(name="Area", value=shop["area"])
    embed.add_field(name="Items for sale", value=shop["items_sold"])
    embed.add_field(name="Price multiplier", value=shop["price_multiplier"])
    embed.add_field(name="Always sells", value=shop["guaranteed_items"], inline=False)

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /shop command.
    @bot.tree.command(name="shop", description="What an AAC shop sells and for how much")
    async def shop(interaction: discord.Interaction, name: str):
        if name.lower() not in shops:
            await interaction.response.send_message("No shop called " + name, ephemeral=True)
            return
        found = shops[name.lower()]
        await interaction.response.send_message(embed=make_embed(found))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @shop.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in shops.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
