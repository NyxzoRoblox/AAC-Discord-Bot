# Daemonite Raider (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Daemonite_Raider)

enemy = {
    "name": "Daemonite Raider",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Daemonite_Raider",
    "caption": "Tore off its own arm to swing it like a sword. An IQ too high...?",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Timestream Entanglement One-Shot",
    "enemy_type": "?",
    "hp": {
        "solo": "28",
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
            "name": "Bash",
            "damage": "8.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Twin Swing",
            "damage": "7 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Bleed (1) per hit",
        },
    ],
}
