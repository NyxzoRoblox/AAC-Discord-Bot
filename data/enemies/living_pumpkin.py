# Living Pumpkin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Living_Pumpkin)

enemy = {
    "name": "Living Pumpkin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Living_Pumpkin",
    "caption": "\"Watch out I have a Scary Face\"",
    "roles": [
        {
            "area": "Hallow Street and in Gourdfire fight (2+ Players)",
            "role": "Event / Special Enemy",
        },
    ],
    "location": "Hallow Street and in Gourdfire fight (2+ Players)",
    "enemy_type": "Plant and Small",
    "hp": {
        "solo": "16",
        "duo": "22",
        "trio": "29",
        "quad": "35",
        "squad": "42",
    },
    "initiative": "1-4?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Pumpkin Flesh", "Gold: 2-5", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Pumpkin Smash",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Crippled (1)",
        },
        {
            "name": "Scary Face",
            "damage": "0",
            "type": "None",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "0",
            "effects": "Vulnerable (3)\nShaken (3)\nFear (1)",
        },
    ],
}
