# Alar, Scion of Ruination (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Alar)

enemy = {
    "name": "Alar, Scion of Ruination",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Alar",
    "caption": "Miss me yet?",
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
        "solo": "120",
        "duo": "204",
        "trio": "288",
        "quad": "372",
        "squad": "456",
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
            "name": "Dance of Darkness",
            "description": "Attacks have a 15% chance to miss Alar. Missing Alar makes you Vulnerable for 2 turns.",
        },
    ],
    "moves": [
        {
            "name": "Drilling Foot",
            "damage": "10% MaxHP + 15% MissingHP (Minimum 12)",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Crippled (2)\nBleed (2)",
        },
        {
            "name": "Nebolous Flicker",
            "damage": "10",
            "type": "Chaos",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "4",
            "effects": "Blinded (2)\nRuptured (2)\nBleed (2)",
        },
        {
            "name": "Reaper Step",
            "damage": "15% CurrentHP (8 Minimum) * 2",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Hemorrhage (3)\nBleed (3)\nCrippled (3)",
        },
        {
            "name": "Spears of Oblivion",
            "damage": "4 * 4",
            "type": "Dark",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Soulrend (1)\nBleed (1)\nMortal Wound (1)",
        },
    ],
}
