# Terrorwood Golem (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Terrorwood_Golem)

enemy = {
    "name": "Terrorwood Golem",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Terrorwood_Golem",
    "caption": "\"Hug a Tree\"",
    "roles": [
        {
            "area": "Pumpkin Road",
            "role": "Event / Special Enemy",
        },
    ],
    "location": "Pumpkin Road",
    "enemy_type": "Terrorwood",
    "hp": {
        "solo": "26",
        "duo": "36",
        "trio": "47",
        "quad": "57",
        "squad": "68",
    },
    "initiative": "2-5?",
    "dodge_chance": "5%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": [
        "Dragon's Hoard",
        "Grovefarm Wildchews",
        "Master's Soul-Snatchers",
        "Mr. Bone's Wild Ride",
        "Gold: 5-8",
        "XP: ?",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Terrorwood Swipe",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "None",
        },
        {
            "name": "Harrowing Beatdown",
            "damage": "4.5 * 3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Crippled (1 per Hit)",
        },
    ],
}
