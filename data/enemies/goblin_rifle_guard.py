# Goblin Rifle Guard (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin_Rifle_Guard)

enemy = {
    "name": "Goblin Rifle Guard",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin_Rifle_Guard",
    "caption": "Back up, a bit for me",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "Forest - Busted Caravan",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "17",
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
    "drops": ["Goblin Ear", "Minor Healing Potion", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Load Musket",
            "type": "Status",
            "target": "Self",
            "energy": "0",
            "cooldown": "?",
            "effects": "Psyched (2)",
        },
        {
            "name": "Musket Fire",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
        },
        {
            "name": "Flee",
            "target": "Self",
            "energy": "0",
            "cooldown": "?",
            "notes": "Goblin Rifle Guard flees, removing himself from the battlefield and denying any gold, XP, and drops associated with killing them. They are far more likely to flee when under 50% HP.",
        },
    ],
}
