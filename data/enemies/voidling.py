# Voidling (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Voidling)

enemy = {
    "name": "Voidling",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Voidling",
    "caption": "How are they even born?",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - Portal in the Dungeon",
    "enemy_type": "Voidbeing",
    "hp": {
        "solo": "51",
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
    "drops": ["Abyssal Mass", "Shard of Void", "Gold: 12", "XP: 65"],
    "passives": [],
    "moves": [
        {
            "name": "Dark Plasma",
            "damage": "5",
            "type": "Force",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "MaxHPDamage (2.5%)\nVoidblaze (1)",
        },
        {
            "name": "Starlight Restoration",
            "damage": "8 + 12% MaxHeal",
            "type": "Healing",
            "target": "All Allies",
            "energy": "1",
            "cooldown": "4",
        },
        {
            "name": "Void Rush",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Voidblaze (2)\nBleed (2)\nHemorrhage (3)",
        },
    ],
}
