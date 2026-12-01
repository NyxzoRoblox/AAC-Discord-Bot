# Drakai Warpriest (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Drakai_Warpriest)

enemy = {
    "name": "Drakai Warpriest",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Drakai_Warpriest",
    "caption": "No cooldown heals",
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
            "name": "Blessing of the Spider Queen",
            "damage": "8 + 7.5% MaxHealth",
            "type": "Healing",
            "target": "All Allies",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Touch of the Arachnid",
            "damage": "6",
            "type": "Poison",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "3",
            "effects": "Poison (3)\nDoom (3)",
        },
        {
            "name": "Queen's Consuming Web",
            "damage": "9",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "35% Lifesteal\nPoison (3)\nCrippled (2)",
        },
    ],
}
