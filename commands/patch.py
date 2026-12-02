import discord
from discord import app_commands

from data.patch_list import patch_list

# All game versions the bot knows, looked up by their version number.
# (The list of patch files is in data/patch_list.py.)
patches = {}
for patch in patch_list:
    patches[patch["name"]] = patch


def make_embed(patch):
    # Builds the Discord message box for one version's patch notes.
    # The top has room for 4096 letters, so long notes are cut and link to the wiki.
    notes = patch["notes"]
    if len(notes) > 3800:
        notes = notes[:3800] + "...\n\n**Full notes on the wiki (click the title).**"

    title = "Version " + patch["name"] + ": " + patch["title"]
    embed = discord.Embed(title=title[:256], url=patch["url"], description=notes)

    embed.add_field(name="Release date", value=patch["release_date"])

    embed.set_footer(text="Source: AAC Wiki")
    return embed


async def setup(bot):
    # The /patch command.
    @bot.tree.command(name="patch", description="Patch notes for an AAC version")
    async def patch(interaction: discord.Interaction, version: str):
        if version not in patches:
            await interaction.response.send_message("No version called " + version, ephemeral=True)
            return
        found = patches[version]
        await interaction.response.send_message(embed=make_embed(found))

    # Version suggestions while the user is typing (Discord shows at most 25).
    @patch.autocomplete("version")
    async def suggest_versions(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in patches.values():
            if current in found["name"]:
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
