# Private (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Private)

enemy = {
    "name": "Private",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Private",
    "caption": "Crikey!",
    "roles": [
        {
            "area": "Sewers",
            "role": "Other Enemy",
        },
    ],
    "location": "Sewers - Mysterious Cheese",
    "enemy_type": "?",
    "hp": {
        "solo": "32",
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
    "drops": ["Mutated Rat Hide", "Mutated Rat Eye", "Cheesium Sword", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Shinobi Slash",
            "damage": "11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Shuriken Toss",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "5",
            "effects": "Crippled (2)\nBleed (1)\nVulnerable (1)",
        },
        {
            "name": "Out Maneuvered",
            "damage": "14",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "effects": "Displaed (3)\nBleed (1)\nHemorrhage (2)",
        },
    ],
}
