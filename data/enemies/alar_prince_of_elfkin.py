# Alar, Prince of Elfkin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Alar)

enemy = {
    "name": "Alar, Prince of Elfkin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Alar",
    "caption": "Let's dance",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Mini-Boss",
        },
        {
            "area": "Timestream Entanglement One-shot Subareas",
            "role": "Mini-Boss",
        },
        {
            "area": "Timestream Entanglement One-Shot",
            "role": "Event Boss",
        },
    ],
    "location": "Event",
    "enemy_type": "?",
    "hp": {
        "solo": "100",
        "duo": "170",
        "trio": "240",
        "quad": "310",
        "squad": "380",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["?", "Gold: ?", "XP: ?"],
    "passives": [
        {
            "name": "Budding Ruin",
            "description": "Alar is able to dodge undodgeable attacks. Something is off with Alar...",
        },
        {
            "name": "Dance of Blades",
            "description": "Landing melee abilities grants 5% dodge chance per hit up to 50%. Getting hit reduces these stacks by half.",
        },
    ],
    "moves": [
        {
            "name": "Decapitate",
            "damage": "10% MissingHP (10 Minimum)",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Graceful Carving",
            "damage": "10% CurrentHP (8 Minimum) * 2",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Bleed (2)\nHemorrhage (1)",
        },
        {
            "name": "Ancestral Spears",
            "damage": "? * 5",
            "type": "Dark/Chaos",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "5",
            "effects": "Mortal Wound (3)\nBleed (3)\nSoulrend (3)",
        },
        {
            "name": "King's Eye",
            "damage": "10",
            "type": "Psychic",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Stunned (1)\nMental Instability (3)",
        },
        {
            "name": "Leafblade Cyclone",
            "damage": "5% MaxHP (7 Minimum) * 3",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "?",
            "effects": "Bleed (1)",
        },
    ],
}
