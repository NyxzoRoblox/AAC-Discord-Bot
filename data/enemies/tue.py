# Tue (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Duelist)

enemy = {
    "name": "Tue",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Duelist",
    "caption": "Et Tue, brute?",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Area Boss",
        },
        {
            "area": "Timestream Entanglement One-Shot bosses",
            "role": "Boss",
        },
        {
            "area": "Timestream Entanglement One-Shot",
            "role": "Event Boss",
        },
    ],
    "location": "Event",
    "enemy_type": "?",
    "hp": {
        "solo": "70",
        "duo": "119",
        "trio": "168",
        "quad": "217",
        "squad": "266",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Rock Fragments", "Gold: ?", "XP: ?"],
    "passives": [
        {
            "name": "Duelist Prerogative",
            "description": "Takes 1.2x melee and status damage but takes 0.5x ranged and projectile damage. If attacked with an AoE attack, gains counter stacks equal to the number of alive players.",
        },
    ],
    "moves": [
        {
            "name": "Unbreakable Slash",
            "damage": "10% MaxHP (7 Minimum)",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Honorable Thrust",
            "damage": "15",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Bleed (5)\nHemorrhage (2)\nMortal Wound (3)",
        },
    ],
}
