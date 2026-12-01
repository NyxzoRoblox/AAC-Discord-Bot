# Granny (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Granny)

enemy = {
    "name": "Granny",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Granny",
    "caption": "Your ass is getting sent to the retirement home",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "Forest - Grandma's House",
    "enemy_type": "?",
    "hp": {
        "solo": "40",
        "duo": "68",
        "trio": "96",
        "quad": "124",
        "squad": "152",
    },
    "initiative": "5",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Cook Book", "Granny Mits", "Granny's Glasses", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Granny Kick",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Pie Throw",
            "damage": "8",
            "type": "Force",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "?",
            "effects": "Demoralized (3)\nVulnerable (3)",
        },
        {
            "name": "Granny Kick Barrage",
            "damage": "4.5 x 3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Crippled (3)\nFractured (3)",
        },
    ],
}
