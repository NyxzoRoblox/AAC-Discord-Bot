# Obsidian Slugger (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Obsidian_Slugger)

enemy = {
    "name": "Obsidian Slugger",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Obsidian_Slugger",
    "caption": "That's NOT how mafia works.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
    ],
    "location": "Dungeon - Kobold Mafia",
    "enemy_type": "Draconic",
    "hp": {
        "solo": "36",
        "duo": "61",
        "trio": "86",
        "quad": "112",
        "squad": "137",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 27", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Seven Scale Smasher",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Break Em!",
            "damage": "4.5 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Vulnerable (1)\nCrippled (1) per hit",
        },
        {
            "name": "Crack Em!",
            "damage": "18",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "effects": "Vulnerable (2)\nCrippled (2)",
        },
    ],
}
