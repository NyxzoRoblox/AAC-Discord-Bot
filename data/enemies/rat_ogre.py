# Rat Ogre (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rat_Ogre)

enemy = {
    "name": "Rat Ogre",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rat_Ogre",
    "caption": "Beautiful dropkicks",
    "roles": [
        {
            "area": "Sewers",
            "role": "Area Boss",
        },
        {
            "area": "Sewers",
            "role": "Boss",
        },
    ],
    "location": "?",
    "enemy_type": "?",
    "hp": {
        "solo": "80",
        "duo": "136",
        "trio": "192",
        "quad": "248",
        "squad": "304",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 45", "XP: 44"],
    "passives": [],
    "moves": [
        {
            "name": "Rat Ogre Punch",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "None",
        },
        {
            "name": "Take a Chunk",
            "damage": "14",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Bleed (3)",
        },
        {
            "name": "Ratling Dropkick",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "effects": "Stunned (1)\nFractured (2)",
        },
    ],
}
