import random

import discord

from data.enemy_list import enemy_list
from data.status_list import status_list

scores = {}

enemy_names = []
for enemy in enemy_list:
    enemy_names.append(enemy["name"])
status_names = []
for status in status_list:
    status_names.append(status["name"])


def hide_name(text, name):
    start = text.lower().find(name.lower())
    while start != -1:
        text = text[:start] + "???" + text[start + len(name):]
        start = text.lower().find(name.lower())
    return text


def make_options(answer, all_names):
    options = [answer]
    while len(options) < 4:
        name = random.choice(all_names)
        if name not in options:
            options.append(name)
    random.shuffle(options)
    return options


def enemy_question():
    enemy = random.choice(enemy_list)
    while enemy["hp"]["solo"] == "?":
        enemy = random.choice(enemy_list)

    clues = "**HP (solo):** " + enemy["hp"]["solo"] + "\n"
    clues = clues + "**Role:** " + enemy["roles"][0]["role"] + "\n"
    clues = clues + "**Location:** " + enemy["location"] + "\n"
    if enemy["moves"] != []:
        move = random.choice(enemy["moves"])
        clues = clues + "**One of its moves:** " + move["name"] + "\n"
    clues = hide_name(clues, enemy["name"])
    return "Which enemy is this?", clues, enemy["name"], make_options(enemy["name"], enemy_names)


def status_question():
    status = random.choice(status_list)

    clues = "**What it does:** " + status["effect"][:1500] + "\n"
    clues = clues + "**Type:** " + status["kind"] + "\n"
    clues = hide_name(clues, status["name"])
    return "Which status effect is this?", clues, status["name"], make_options(status["name"], status_names)


def check_answer(player, picked, answer):
    if player not in scores:
        scores[player] = 0
    if picked == answer[:100]:
        scores[player] = scores[player] + 1
        return "Correct! It was **" + answer + "**. Your score: " + str(scores[player])
    return "Wrong! It was **" + answer + "**. Your score: " + str(scores[player])


def leaderboard_text():
    ranking = []
    for player in scores:
        ranking.append([scores[player], player])
    ranking.sort(reverse=True)

    text = ""
    place = 1
    for pair in ranking[:10]:
        text = text + str(place) + ". <@" + str(pair[1]) + "> - " + str(pair[0]) + " points\n"
        place = place + 1
    return text


class AnswerMenu(discord.ui.View):
    def __init__(self, answer, options):
        super().__init__(timeout=300)  
        self.answer = answer
        self.answered = []  

        self.menu = discord.ui.Select(placeholder="Pick your answer...")
        for option in options:
            self.menu.add_option(label=option[:100], value=option[:100])
        self.menu.callback = self.picked
        self.add_item(self.menu)

    async def picked(self, interaction: discord.Interaction):
        player = interaction.user.id
        if player in self.answered:
            await interaction.response.send_message("You already answered this one!", ephemeral=True)
            return
        self.answered.append(player)

        text = check_answer(player, self.menu.values[0], self.answer)
        await interaction.response.send_message(text, ephemeral=True)


async def setup(bot):
    @bot.tree.command(name="trivia", description="Guess the AAC enemy or status effect from the clues")
    async def trivia(interaction: discord.Interaction):
        if random.choice(["enemy", "status"]) == "enemy":
            question, clues, answer, options = enemy_question()
        else:
            question, clues, answer, options = status_question()

        embed = discord.Embed(title=question, description=clues, color=discord.Color.gold())
        embed.set_footer(text="Everyone can answer once · Right answer = +1 point · /leaderboard for scores")
        await interaction.response.send_message(embed=embed, view=AnswerMenu(answer, options))

    @bot.tree.command(name="leaderboard", description="Top AAC trivia scores")
    async def leaderboard(interaction: discord.Interaction):
        if scores == {}:
            await interaction.response.send_message("No scores yet. Play with /trivia!")
            return
        embed = discord.Embed(title="Trivia leaderboard", description=leaderboard_text(), color=discord.Color.gold())
        await interaction.response.send_message(embed=embed)
