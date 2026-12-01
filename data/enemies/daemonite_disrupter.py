# Daemonite Disrupter (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Daemonite_Disrupter)

enemy = {
    "name": "Daemonite Disrupter",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Daemonite_Disrupter",
    "caption": "Say cheese!",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Timestream Entanglement One-Shot",
    "enemy_type": "?",
    "hp": {
        "solo": "13",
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
    "drops": ["Metal Scrap", "Leather Scrap", "Gold: 10"],
    "passives": [],
    "moves": [
        {
            "name": "Flashing Lights",
            "damage": "2.5",
            "type": "Chaos",
            "target": "All Enemies",
            "energy": "0",
            "cooldown": "0",
            "effects": "Blinded (1)",
            "notes": "Undodgeable\nUnmissable",
        },
        {
            "name": "Still Life",
            "damage": "8",
            "type": "Chaos",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "effects": "Stunned (1)",
            "notes": "Undodgeable\nUnmissable",
        },
    ],
}
