# Candied Bee (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Candied_Bee)

enemy = {
    "name": "Candied Bee",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Candied_Bee",
    "caption": "\"Does it taste like honey?\"",
    "roles": [
        {
            "area": "Hallow Street",
            "role": "Event / Special Enemy",
        },
    ],
    "location": "Hallow Street",
    "enemy_type": "Small",
    "hp": {
        "solo": "20",
        "duo": "28",
        "trio": "36",
        "quad": "44",
        "squad": "52",
    },
    "initiative": "1-4?",
    "dodge_chance": "5%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": [
        "Candy Corn",
        "Dragon's Hoard",
        "Grovefarm Wildchews",
        "Master's Soul-Snatchers",
        "Mr. Bone's Wild Ride",
        "Gold: 10-20",
        "XP: ?",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Inject Sugar",
            "damage": "3.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison (1)",
        },
        {
            "name": "Sugar Barrage",
            "damage": "3 * 3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "0",
            "effects": "Poison (1 per Hit)",
        },
    ],
}
