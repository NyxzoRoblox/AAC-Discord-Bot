import discord


async def setup(bot):
    @bot.tree.command(name="wiki", description="Link to the AAC wiki")
    async def wiki(interaction: discord.Interaction):
        await interaction.response.send_message("AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Main_Page")
