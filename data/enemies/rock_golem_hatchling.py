# Rock Golem Hatchling (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rock_Golem_Hatchling)

enemy = {
    "name": "Rock Golem Hatchling",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rock_Golem_Hatchling",
    "caption": "ROCK SOLID",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - Strange Rocks",
    "enemy_type": "?",
    "hp": {
        "solo": "25",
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
    "drops": ["Rock Fragments", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Cavernous Crusher",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Gemstone Pierce",
            "damage": "6*2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "effects": "Bleed (1 per hit)",
        },
    ],
}
