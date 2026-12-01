# Thanguard Plainarm (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Thanguard_Plainarm)

enemy = {
    "name": "Thanguard Plainarm",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Thanguard_Plainarm",
    "caption": "WELCOME TO THE UNDERGROUND",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - A Dark Tomb",
    "enemy_type": "?",
    "hp": {
        "solo": "43",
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
    "drops": ["Forgotten Soul", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Ancient Wrath",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Crippled (1)",
        },
        {
            "name": "Rattler",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "7",
            "effects": "Stunned (1)",
        },
        {
            "name": "Protector of the Lost",
            "healing": "10",
            "type": "Status",
            "target": "All Allies",
            "energy": "2",
            "cooldown": "10",
            "effects": "Rallied (3)",
        },
    ],
}
