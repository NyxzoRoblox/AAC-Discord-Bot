# Goblin Chief (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin_Chief)

enemy = {
    "name": "Goblin Chief",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin_Chief",
    "caption": "Bro got that village buffet build",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "Forest - A Peculiar Camp",
    "enemy_type": "?",
    "hp": {
        "solo": "65",
        "duo": "111",
        "trio": "156",
        "quad": "201",
        "squad": "247",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gladitorial Soul", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Club Smash",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Belly Flop",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Crippled (2)",
        },
        {
            "name": "Beatdown",
            "damage": "13",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "?",
            "effects": "Stunned (1)",
        },
    ],
}
