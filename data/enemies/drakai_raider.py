# Drakai Raider (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Drakai_Raider)

enemy = {
    "name": "Drakai Raider",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Drakai_Raider",
    "caption": "There simply isn't a joke to make about this enemy",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Ancient Battlefield",
    "enemy_type": "?",
    "hp": {
        "solo": "29-32",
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
    "drops": ["Elvish Metal Fragment", "Medium Ruby", "Gold: 12", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Swift Slash",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison (1)",
        },
        {
            "name": "Cross Slashes",
            "damage": "9 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (1) per hit",
        },
        {
            "name": "Spider Strike",
            "damage": "18",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "6",
            "effects": "Poison (3)\nFear (1)",
        },
    ],
}
