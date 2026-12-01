# Spooky Slime (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Spooky_Slime)

enemy = {
    "name": "Spooky Slime",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Spooky_Slime",
    "caption": "\"You fear Slimes? I'm even worst...\"",
    "roles": [
        {
            "area": "Spooky Science",
            "role": "Event / Special Enemy",
        },
    ],
    "location": "Spooky Science",
    "enemy_type": "Gelatinous",
    "hp": {
        "solo": "28",
        "duo": "39",
        "trio": "50",
        "quad": "62",
        "squad": "73",
    },
    "initiative": "1-4?",
    "dodge_chance": "5%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": [
        "Acidic Sludge",
        "Dragon's Hoard",
        "Grovefarm Wildchews",
        "Master's Soul-Snatchers",
        "Mr. Bone's Wild Ride",
        "Gold: 10-15",
        "XP: ?",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Toxic Syrup Spit",
            "damage": "5",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison (2)",
        },
        {
            "name": "Candy Haul",
            "damage": "3.5 * 2",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (1 per Hit)",
        },
    ],
}
