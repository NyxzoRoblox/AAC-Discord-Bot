# Goblin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin)

enemy = {
    "name": "Goblin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin",
    "caption": "MEGA KNIGHT!!!!!!",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "The Forest - Normal Encounters",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "15-19",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "5-8",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": ["Goblin Ear", "Leather Scrap", "Cloth", "Gold: 10-16", "XP: 15-17"],
    "passives": [],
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
}
