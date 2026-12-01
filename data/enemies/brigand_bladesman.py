# Brigand Bladesman (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Brigand_Bladesman)

enemy = {
    "name": "Brigand Bladesman",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Brigand_Bladesman",
    "caption": "John AAC",
    "roles": [
        {
            "area": "Forest",
            "role": "Trainer",
        },
    ],
    "location": "The Forest - A Travelling Bard",
    "enemy_type": "?",
    "hp": {
        "solo": "14-16",
        "duo": "20-22",
        "trio": "25-29",
        "quad": "31-35",
        "squad": "36-42",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Metal Scrap", "Leather Scrap", "Gold: 10"],
    "passives": [],
    "moves": [
        {
            "name": "Light Slash",
            "damage": "3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Double Slash",
            "damage": "9 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "0",
        },
    ],
}
