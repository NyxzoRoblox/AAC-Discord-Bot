# Scientist (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Scientist)

enemy = {
    "name": "Scientist",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Scientist",
    "caption": "Couldn't he cure cancer or something instead of this?",
    "roles": [
        {
            "area": "Sewers",
            "role": "Area Boss",
        },
        {
            "area": "Sewers",
            "role": "Boss",
        },
    ],
    "location": "?",
    "enemy_type": "?",
    "hp": {
        "solo": "30",
        "duo": "51",
        "trio": "72",
        "quad": "93",
        "squad": "114",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 0", "XP: 30"],
    "passives": [
        {
            "name": "Scientist",
            "description": "Take 0.1x damage from all sources when another ally is alive.",
        },
    ],
    "moves": [
        {
            "name": "Toxin X",
            "damage": "8",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X (1)\nUndodgeable",
        },
        {
            "name": "Doomed Press",
            "damage": "5 + 8% MaxHeal",
            "type": "Healing",
            "target": "All Allies",
            "energy": "1",
            "cooldown": "3",
        },
        {
            "name": "Live to Serve",
            "type": "Status",
            "target": "Single Ally",
            "energy": "2",
            "cooldown": "0",
            "effects": "Genetic Instability (2)",
        },
        {
            "name": "Appeal to Authority",
            "type": "Summon",
            "target": "Summon",
            "energy": "3",
            "cooldown": "4",
            "effects": "Summons a Toxic Ratkin",
        },
    ],
}
