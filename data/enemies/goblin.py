# Goblin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin)

enemy = {
    "enemy_type": "?, Small",
    "initiative": "5-8",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "130%",
    "drops": ["Goblin Ear", "Leather Scrap", "Cloth", "Gold: 10-16", "XP: 15-17"],
    "location": "The Forest - Normal Encounters",
    "name": "Goblin",
    "caption": "MEGA KNIGHT!!!!!!",
    "page": "Goblin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin",
    "hp": {
        "solo": "15-19",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "moves": [
        {
            "name": "Tiny Strike",
            "damage": "4.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Jugg",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "notes": "Steals the targets golds.",
        },
    ],
    "passives": [],
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
}
