# Two Gun Thomas (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Two_Gun_Thomas)

enemy = {
    "name": "Two Gun Thomas",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Two_Gun_Thomas",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - Deadend Saloon",
    "enemy_type": "?",
    "hp": {
        "solo": "45",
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
    "drops": ["Sand In A Bottle", "Revenant Soul", "Gold: 50", "XP: 11"],
    "passives": [],
    "moves": [
        {
            "name": "Two Gun Salute",
            "damage": "8 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "All For One",
            "damage": "5 * 6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
        },
        {
            "name": "One For All",
            "damage": "6 * 3",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "3",
        },
        {
            "name": "Sinful Shell",
            "damage": "66.6",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "5",
            "cooldown": "999",
            "effects": "Fractured (6)\nStunned (1)",
        },
    ],
}
