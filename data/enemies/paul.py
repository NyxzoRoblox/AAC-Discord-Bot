# Paul (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Paul)

enemy = {
    "name": "Paul",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Paul",
    "caption": "Masha left Paul unsupervised.",
    "roles": [
        {
            "area": "Forest",
            "role": "Trainer",
        },
    ],
    "location": "Forest - A Resting Druid",
    "enemy_type": "Animal / Coated",
    "hp": {
        "solo": "46",
        "duo": "78",
        "trio": "110",
        "quad": "143",
        "squad": "175",
    },
    "initiative": "4-6?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Maul",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Call of the Grove",
            "damage": "3 * 3",
            "type": "Thunder",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Shaken (3)",
        },
        {
            "name": "Headlong Charge",
            "damage": "14",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "4",
            "effects": "Fractured (3), Displaced (2)\nUndodgeable",
        },
    ],
}
