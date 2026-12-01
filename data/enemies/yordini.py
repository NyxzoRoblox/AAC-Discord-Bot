# Yordini (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Yordini)

enemy = {
    "name": "Yordini",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Yordini",
    "caption": "My bard does NOT do all this",
    "roles": [
        {
            "area": "Forest",
            "role": "Trainer",
        },
    ],
    "location": "The Forest - A Travelling Bard",
    "enemy_type": "?",
    "hp": {
        "solo": "40",
        "duo": "68",
        "trio": "96",
        "quad": "124",
        "squad": "152",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Endless Soul"],
    "passives": [],
    "moves": [
        {
            "name": "Brain Bash",
            "damage": "9",
            "type": "Psychic",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Demoralized (2), Fractured (1)",
            "notes": "Unblockable\nUndodgeable",
        },
        {
            "name": "Shattering",
            "damage": "11.5",
            "type": "Thunder",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "?",
            "effects": "Fractured (3),Shaken (3), Deafened (3)",
            "notes": "Unblockable",
        },
    ],
}
