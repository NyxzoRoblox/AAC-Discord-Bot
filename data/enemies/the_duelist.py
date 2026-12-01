# The Duelist (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Duelist)

enemy = {
    "name": "The Duelist",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Duelist",
    "caption": "tips fedora",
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
    "drops": ["Soul of the Rembered", "Gold: ?", "XP: ?"],
    "passives": [
        {
            "name": "Life from Stone",
            "description": "All incoming damage is reduced to 1 damage. Taking ability damage loses 1 stack. At 1 stack, the next ability deals its full damage, and the stacks reset. At the start of your turn, gain a counter stack equal to the amount of alive players - 1.",
        },
    ],
    "moves": [
        {
            "name": "Breaker Slash",
            "damage": "10% Current HP (6 Minimum)",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Downward Slice",
            "damage": "11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "3",
            "effects": "Bleed (2)\nHemorrhage (2)",
        },
        {
            "name": "Stoic Thrust",
            "damage": "10% MaxHP (10 Minimum)",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Bleed (5)\nMortal Wound (3)",
        },
        {
            "name": "Corrupt Spewing",
            "damage": "11",
            "type": "Acid",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "5",
            "effects": "Doom (4)\nPoison (3)",
        },
    ],
}
