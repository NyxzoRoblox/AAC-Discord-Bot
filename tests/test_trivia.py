# /// script
# requires-python = ">=3.12,<3.14"
# dependencies = ["discord.py", "python-dotenv"]
# ///
# Tests for /trivia. Run them from the bot folder with:  uv run tests/test_trivia.py

import asyncio
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent.parent))  # so "commands" and "data" can be found

from commands import trivia


def test_options_have_4_different_answers():
    for _ in range(500):
        options = trivia.make_options("Goblin", trivia.enemy_names)
        assert len(options) == 4
        assert "Goblin" in options
        for option in options:
            assert options.count(option) == 1


def test_hide_name_hides_every_copy():
    assert trivia.hide_name("Move: Feyling's Mark", "Feyling") == "Move: ???'s Mark"
    assert trivia.hide_name("Doom deals damage. When doom ends", "Doom") == "??? deals damage. When ??? ends"
    assert trivia.hide_name("Nothing to hide here", "Goblin") == "Nothing to hide here"


def test_enemy_questions():
    for _ in range(500):
        question, clues, answer, options = trivia.enemy_question()
        assert question == "Which enemy is this?"
        assert answer in options
        assert len(options) == 4
        assert answer.lower() not in clues.lower()
        assert "**HP (solo):** ?" not in clues


def test_status_questions():
    for _ in range(500):
        question, clues, answer, options = trivia.status_question()
        assert question == "Which status effect is this?"
        assert answer in options
        assert len(options) == 4
        assert answer.lower() not in clues.lower()
        assert len(clues) <= 4096  # Discord's limit for the message text


def test_right_answer_gives_a_point():
    trivia.scores.clear()
    text = trivia.check_answer(111, "Goblin", "Goblin")
    assert text.startswith("Correct!")
    assert trivia.scores[111] == 1


def test_wrong_answer_gives_no_point():
    trivia.scores.clear()
    text = trivia.check_answer(222, "Rat", "Goblin")
    assert text.startswith("Wrong!")
    assert "Goblin" in text
    assert trivia.scores[222] == 0


def test_leaderboard_is_highest_first():
    trivia.scores.clear()
    trivia.scores[1] = 2
    trivia.scores[2] = 5
    trivia.scores[3] = 1
    text = trivia.leaderboard_text()
    assert text.startswith("1. <@2> - 5 points")
    assert text.index("<@1>") < text.index("<@3>")


def test_leaderboard_shows_top_10_only():
    trivia.scores.clear()
    for player in range(15):
        trivia.scores[player] = player
    text = trivia.leaderboard_text()
    assert text.count("points") == 10
    assert "<@14>" in text
    assert "<@0>" not in text


def test_answer_menu_has_the_4_options():
    # Discord dropdowns can only be made while the bot is running, so we start a tiny one here.
    async def build():
        return trivia.AnswerMenu("Goblin", ["Goblin", "Rat", "Bee", "Spider"])

    menu = asyncio.run(build())
    labels = []
    for option in menu.menu.options:
        labels.append(option.label)
    assert labels == ["Goblin", "Rat", "Bee", "Spider"]


tests = [
    test_options_have_4_different_answers,
    test_hide_name_hides_every_copy,
    test_enemy_questions,
    test_status_questions,
    test_right_answer_gives_a_point,
    test_wrong_answer_gives_no_point,
    test_leaderboard_is_highest_first,
    test_leaderboard_shows_top_10_only,
    test_answer_menu_has_the_4_options,
]
for test in tests:
    test()
    print("PASS", test.__name__)
print("All", len(tests), "trivia tests passed!")
trivia.scores.clear()
