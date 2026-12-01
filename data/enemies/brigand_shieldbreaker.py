# Brigand Shieldbreaker (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Brigand_Shieldbreaker)

enemy = {
    "name": "Brigand Shieldbreaker",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Brigand_Shieldbreaker",
    "caption": "Why don't we get an axe?",
    "roles": [
        {
            "area": "Forest",
            "role": "Trainer",
        },
    ],
    "location": "The Forest - A Travelling Bard",
    "enemy_type": "?",
    "hp": {
        "solo": "13-15",
        "duo": "18-21",
        "trio": "23-27",
        "quad": "29-33",
        "squad": "34-39",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Metal Scrap", "Leather Scrap", "Gold: 15"],
    "passives": [],
    "moves": [
        {
            "name": "Spill Guts",
            "damage": "6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Fight Dirty",
            "damage": "3 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "0",
            "effects": "Bleed (2)",
        },
    ],
}
