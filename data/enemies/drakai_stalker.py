# Drakai Stalker (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Drakai_Stalker)

enemy = {
    "name": "Drakai Stalker",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Drakai_Stalker",
    "caption": "If they use daggers, what exactly was Gloom Stalker named after?",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Ancient Battlefield",
    "enemy_type": "?",
    "hp": {
        "solo": "23-26",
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
    "drops": ["Elvish Metal Fragment", "Medium Ruby", "Gold: 14", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Blade Stroke",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Poison Dart",
            "damage": "4",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "3",
            "effects": "Poison (2)",
        },
        {
            "name": "Salt in the Wound",
            "damage": "7 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (1)\nBleed (1) per hit\nPoisonStackDamage (1)",
        },
    ],
}
