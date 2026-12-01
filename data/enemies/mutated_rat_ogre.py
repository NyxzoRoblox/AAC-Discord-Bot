# Mutated Rat Ogre (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Mutated_Rat_Ogre)

enemy = {
    "name": "Mutated Rat Ogre",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Mutated_Rat_Ogre",
    "caption": "Ratoraga",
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
    "enemy_type": "Mutated",
    "hp": {
        "solo": "150",
        "duo": "255",
        "trio": "360",
        "quad": "465",
        "squad": "570",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Decaying Soul", "Gold: 52", "XP: 83"],
    "passives": [
        {
            "name": "Perpetual Mutation",
            "description": "After taking damage from any source, gain a permanent 10% damage resistance against that damage type (up to 50%).",
        },
    ],
    "moves": [
        {
            "name": "Armblade Slash",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X (1)",
        },
        {
            "name": "Irradiated Clawing",
            "damage": "9 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Toxin X (1)\nBleed (1) per hit",
        },
        {
            "name": "Expunge Toxins",
            "damage": "8",
            "type": "Poison",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Toxin X (3)",
        },
        {
            "name": "Rabid Lunge",
            "damage": "13",
            "type": "Physical",
            "target": "Line",
            "energy": "2",
            "cooldown": "3",
            "effects": "Toxin X (3)\nBleed (3)",
        },
    ],
}
