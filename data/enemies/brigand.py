# Brigand (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Brigand)

enemy = {
    "name": "Brigand",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Brigand",
    "caption": "Why are they all bald?",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - The Empire",
    "enemy_type": "?",
    "hp": {
        "solo": "17-20",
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
    "drops": ["Metal Scrap", "Leather Scrap", "Gold: ? XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Cut Em Down",
            "damage": "3 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Mortal Strike",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Mortal Wound (3)",
        },
    ],
}
