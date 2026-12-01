# Slime (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Slime)

enemy = {
    "name": "Slime",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Slime",
    "caption": "The Real Slime Shady",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "Gelatinous",
    "hp": {
        "solo": "35-42",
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
    "drops": ["Slime Chunk", "Metal Scrap", "Leather Scrap", "Fluorescent Flower", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Slime Spit",
            "damage": "3",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison (2)",
        },
        {
            "name": "Slime Devour",
            "damage": "3 x 4",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (1) per hit",
        },
    ],
}
