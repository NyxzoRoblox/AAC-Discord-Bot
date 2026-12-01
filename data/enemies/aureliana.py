# Aureliana (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Aureliana)

enemy = {
    "name": "Aureliana",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Aureliana",
    "caption": "Ender of solo runs.",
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
    "initiative": "3",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bloody Fang", "Vial of Vampire's Blood", "Gold: 0", "XP: 0"],
    "passives": [
        {
            "name": "Carnifex",
            "description": "At the start of your turn, if an enemy is below 15% max HP, they are instantly executed. This heals you for 20% of your maximum HP and grants a stack of Venator.",
        },
    ],
    "moves": [
        {
            "name": "Hunter's Strike",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Draining Claws",
            "damage": "7 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "3",
            "effects": "25% Lifesteal\nBleed (2) per hit\nBleedStackDamage (2)",
        },
        {
            "name": "Crazed Cackle",
            "damage": "14",
            "type": "Thunder",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Deafened (3)\nBleed (2)\nShaken (2)",
        },
        {
            "name": "Dreadful Descent",
            "damage": "10",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Fractured (2)\nCrippled (2)\nBleedStackDamage (1)\nPrecision (10%)\nUndodgeable",
        },
    ],
}
