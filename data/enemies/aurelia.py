# Aurelia (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Aurelia)

enemy = {
    "name": "Aurelia",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Aurelia",
    "caption": "Do You Bleed?",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - Crimson Forge",
    "enemy_type": "?",
    "hp": {
        "solo": "150",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "7",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bloody Fang", "Vial of Vampire's Blood", "Gold: 0", "XP: 0"],
    "passives": [
        {
            "name": "Sanguinarius",
            "description": "While this unit is on the field, if an enemy has 5 or more bleed stacks, they take an additional 7.5% max HP bleed damage.",
        },
    ],
    "moves": [
        {
            "name": "Fang of the Hungerer",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (2)",
        },
        {
            "name": "Softening Tactic",
            "damage": "10 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "25% Lifesteal\nBleed (4 per hit)",
        },
        {
            "name": "Crimson Hooks",
            "damage": "4% Missing HP (7 minimum) * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "25% Lifesteal\nHemorrhage (1 per hit)\nConsumes Bleed stacks for damage.",
        },
        {
            "name": "Red Flash",
            "damage": "10 * 3",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "5",
            "effects": "25% Lifesteal\nBleed (1 per hit)\nUndodgeable",
        },
    ],
}
