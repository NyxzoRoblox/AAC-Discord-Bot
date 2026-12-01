# Clockwork Daemonite (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Clockwork_Daemonite)

enemy = {
    "name": "Clockwork Daemonite",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Clockwork_Daemonite",
    "caption": "Verify your clock",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Timestream Entanglement One-Shot",
    "enemy_type": "?",
    "hp": {
        "solo": "18",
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
    "drops": ["Gold: ?", "XP:?"],
    "passives": [],
    "moves": [
        {
            "name": "Squeeze of Death",
            "damage": "5 * 2",
            "type": "Chaos",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1) per hit",
        },
        {
            "name": "Time Crisis",
            "damage": "14",
            "type": "Chaos",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Crippled (3), Fractured (3)",
        },
    ],
}
