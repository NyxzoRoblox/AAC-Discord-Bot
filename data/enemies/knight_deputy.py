# Knight Deputy (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Knight_Deputy)

enemy = {
    "name": "Knight Deputy",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Knight_Deputy",
    "caption": "Rally machine",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Trainer",
        },
    ],
    "location": "Dungeon - Knight's Caravan",
    "enemy_type": "?",
    "hp": {
        "solo": "52",
        "duo": "88",
        "trio": "125",
        "quad": "161",
        "squad": "198",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 34", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Knight Slash",
            "damage": "11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Lay on Hands",
            "healing": "17(?)",
            "type": "Status",
            "target": "Single Ally",
            "energy": "1",
            "cooldown": "4",
            "effects": "Imbued (2)",
        },
        {
            "name": "Rally",
            "type": "Status",
            "target": "All Allies",
            "energy": "3",
            "cooldown": "6",
            "effects": "Rallied (3)",
        },
    ],
}
