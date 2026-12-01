# Clown (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Clown)

enemy = {
    "name": "Clown",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Clown",
    "caption": "\"Despite Everything it's still you\"",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - Carnival",
    "enemy_type": "?",
    "hp": {
        "solo": "23",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Striped Pants", "Red Nose", "Banana Peel", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Punchline",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Banana Peel",
            "damage": "10",
            "type": "Force",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Crippled (2)",
        },
        {
            "name": "Performance",
            "damage": "14",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "999",
            "effects": "Wonder (3)\nUndodgeable\nUnblockable",
        },
    ],
}
