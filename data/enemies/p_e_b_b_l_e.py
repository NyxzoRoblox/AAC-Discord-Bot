# P.E.B.B.L.E (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/P.E.B.B.L.E)

enemy = {
    "name": "P.E.B.B.L.E",
    "url": "https://anaveragecampaign.miraheze.org/wiki/P.E.B.B.L.E",
    "caption": "Genuine Pain to fight against",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Goblin Engineer Summon",
    "enemy_type": "Construct",
    "hp": {
        "solo": "13-18",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "0",
    "dodge_chance": "Can't Dodge",
    "block_chance": "Can't Block",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "25%",
    "drops": ["Metal Scrap (Guaranteed)", "Gold: 0", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Metallic Bash",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Destruction Beam",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Fire (2)",
        },
        {
            "name": "Electro Blast",
            "damage": "14",
            "type": "Lightning",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "6",
            "effects": "Crippled (3)\nFire (5)\nUndodgeable",
        },
    ],
}
