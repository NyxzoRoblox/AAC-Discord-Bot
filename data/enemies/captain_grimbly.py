# Captain Grimbly (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Captain_Grimbly)

enemy = {
    "name": "Captain Grimbly",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Captain_Grimbly",
    "caption": "WHO THE HELL IS GRIMBLY",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "?",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "22",
        "duo": "37",
        "trio": "53",
        "quad": "68",
        "squad": "84",
    },
    "initiative": "3-4",
    "dodge_chance": "0%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Pyrrhite Bar", "Metal Scrap", "Gold: 15", "XP: 21"],
    "passives": [],
    "moves": [
        {
            "name": "Hammer Smash",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Small Shield Breaker",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Stunned (1)",
        },
        {
            "name": "Rally",
            "target": "All Allies",
            "energy": "3",
            "cooldown": "?",
            "effects": "Rallied (3)",
        },
    ],
}
