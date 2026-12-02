import discord
from discord import app_commands

from data.encounter_list import encounter_list

# All encounters the bot knows, looked up by their name in lowercase.
# (The list of encounter files is in data/encounter_list.py.)
encounters = {}
for encounter in encounter_list:
    encounters[encounter["name"].lower()] = encounter


class ChoiceMenu(discord.ui.View):
    # A dropdown menu with the choices you can pick right now.
    # Picking one shows what happens, and a new dropdown if there are more choices.

    def __init__(self, encounter, choices):
        super().__init__(timeout=600)  # the dropdown works for 10 minutes
        self.encounter = encounter
        self.choices = choices

        self.menu = discord.ui.Select(placeholder="Pick a choice...")
        number = 0
        for choice in choices:
            self.menu.add_option(label=choice["text"][:100], value=str(number))
            number = number + 1
        self.menu.callback = self.picked
        self.add_item(self.menu)

    async def picked(self, interaction: discord.Interaction):
        # Runs when someone picks a choice from the dropdown.
        choice = self.choices[int(self.menu.values[0])]
        text = "**You chose:** " + choice["text"] + "\n\n" + choice["outcome"]
        embed = discord.Embed(title=self.encounter["name"], url=self.encounter["url"], description=text)

        if choice["choices"] == []:
            # No more choices: this is the result.
            embed.set_footer(text="End of the encounter · Source: AAC Wiki")
            await interaction.response.edit_message(embed=embed, view=None)
        else:
            # More choices: show a new dropdown with them.
            embed.set_footer(text="Source: AAC Wiki")
            await interaction.response.edit_message(embed=embed, view=ChoiceMenu(self.encounter, choice["choices"]))


async def setup(bot):
    # The /encounter command.
    @bot.tree.command(name="encounter", description="Play through an AAC encounter's choices")
    async def encounter(interaction: discord.Interaction, name: str):
        if name.lower() not in encounters:
            await interaction.response.send_message("No encounter called " + name, ephemeral=True)
            return
        found = encounters[name.lower()]
        embed = discord.Embed(title=found["name"], url=found["url"], description=found["description"])
        embed.set_footer(text="Source: AAC Wiki")

        if found["choices"] == []:
            await interaction.response.send_message(embed=embed)
        else:
            await interaction.response.send_message(embed=embed, view=ChoiceMenu(found, found["choices"]))

    # Name suggestions while the user is typing (Discord shows at most 25).
    @encounter.autocomplete("name")
    async def suggest_names(interaction: discord.Interaction, current: str):
        suggestions = []
        for found in encounters.values():
            if current.lower() in found["name"].lower():
                suggestions.append(app_commands.Choice(name=found["name"], value=found["name"]))
            if len(suggestions) == 25:
                break
        return suggestions
