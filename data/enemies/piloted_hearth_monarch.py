# Piloted Hearth Monarch (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Piloted_Hearth_Monarch)

enemy = {
    "name": "Piloted Hearth Monarch",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Piloted_Hearth_Monarch",
    "caption": "\"The Underking demands you DIE\"",
    "roles": [
        {
            "area": "Mines",
            "role": "Area Boss",
        },
        {
            "area": "Mines",
            "role": "Boss",
        },
    ],
    "location": "?",
    "enemy_type": "Construct, Pyrrhite",
    "hp": {
        "solo": "129",
        "duo": "219",
        "trio": "310",
        "quad": "400",
        "squad": "490",
    },
    "initiative": "4",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Mechanical Soul", "Gold:", "XP"],
    "passives": [
        {
            "name": "Steam Giant",
            "description": "Piloted Hearth Monarch will always start with Steam Giant, which lasts indefinitely.",
        },
    ],
    "moves": [
        {
            "name": "Hot Knife",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Steam (1) to yourself",
        },
        {
            "name": "Steam Release",
            "damage": "12",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "5",
            "effects": "Burn (2)\nSteam (3) to yourself",
        },
        {
            "name": "Ground Pound",
            "damage": "9.5",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "1",
            "effects": "Steam (3) to yourself",
        },
        {
            "name": "Mountain Shaker",
            "damage": "14",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "0",
            "cooldown": "3",
            "effects": "Requires 8+ stacks of Steam, which also increases ability damage.\nAlways used every 3 turns.",
        },
    ],
}
