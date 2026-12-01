# Drakai Bowman (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Drakai_Bowman)

enemy = {
    "name": "Drakai Bowman",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Drakai_Bowman",
    "caption": "It's Bowmen actually",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Ancient Battlefield",
    "enemy_type": "?",
    "hp": {
        "solo": "26-30",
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
    "drops": ["Elvish Metal Fragment", "Medium Ruby", "Gold: 13", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Shoot Bow",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Hail of Venomous Arrows",
            "damage": "3",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "3",
            "effects": "Poison (1/2)",
        },
        {
            "name": "Viperhead Arrow",
            "damage": "14",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (3)",
        },
    ],
}
