# Radioactive Slime (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Radioactive_Slime)

enemy = {
    "name": "Radioactive Slime",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Radioactive_Slime",
    "caption": "Big boy",
    "roles": [
        {
            "area": "Sewers",
            "role": "Other Enemy",
        },
    ],
    "location": "Sewers - Radioactive Slime Investigation",
    "enemy_type": "?",
    "hp": {
        "solo": "70",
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
    "drops": [
        "Half-Dissolved Skull",
        "Goop Covered Cap",
        "Old Adventurer's Notes",
        "Gold: ?",
        "XP: ?",
    ],
    "passives": [
        {
            "name": "Spit Up",
            "description": "This unit will spit up enemies as it loses health.",
        },
    ],
    "moves": [
        {
            "name": "Irradiated Spit",
            "damage": "8",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X (2)",
        },
        {
            "name": "Sludge Bomb",
            "damage": "14",
            "type": "Acid",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "5",
            "effects": "Toxin X (3)",
        },
        {
            "name": "Toxic Overtaking",
            "damage": "6 * 4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "effects": "Toxin X (1) per hit",
        },
    ],
}
