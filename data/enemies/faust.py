# Faust (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Faust)

enemy = {
    "name": "Faust",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Faust",
    "caption": "Faust knows all outcomes.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - An Ancient Envoy",
    "enemy_type": "?",
    "hp": {
        "solo": "100",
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
    "drops": ["Bloody Fang", "Vial of Vampire's Blood", "Gold: 0", "XP: 0"],
    "passives": [
        {
            "name": "Showmaster",
            "description": "Takes 0.5x damage from all sources when another ally is alive.",
        },
    ],
    "moves": [
        {
            "name": "Crimson Moon Ballad",
            "type": "Status",
            "target": "Self",
            "energy": "0",
            "cooldown": "4",
            "effects": "Ballad - Blood (2)",
        },
        {
            "name": "Sinister Scream",
            "damage": "8",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Vulnerable (1)\nSiphoning Mark (1)\nBleed (2)\nUndodgeable\nUnblockable",
        },
        {
            "name": "Bleeding Note",
            "damage": "10",
            "type": "Dark",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "3",
            "effects": "Bleed (5)\nUndodgeable\nUnblockable",
        },
        {
            "name": "Mind Break",
            "damage": "20",
            "type": "Psychic",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Fear (1)\nCrippled (3)\nDemoralized (5)\nUndodgeable\nUnblockable",
        },
    ],
}
