# Rico (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rico)

enemy = {
    "name": "Rico",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rico",
    "caption": "Kaboom?",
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
    "drops": ["Mutated Rat Hide", "Mutated Rat Eye", "Cheesium Dagger", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Shinobi Stab",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Shuriken Throw",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Bleed (1)",
        },
        {
            "name": "Speed Blitz",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "effects": "Bleed (1)\nHemorrhage (2)",
        },
    ],
}
