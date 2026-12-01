# Injured Scientist (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Scientist)

enemy = {
    "name": "Injured Scientist",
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
        "solo": "20",
        "duo": "34",
        "trio": "48",
        "quad": "62",
        "squad": "76",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 0", "XP: 20"],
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
            "name": "Appeal to Authority",
            "type": "Summon",
            "target": "Summon",
            "energy": "3",
            "cooldown": "4",
            "effects": "Summons a Toxic Ratkin",
        },
    ],
}
