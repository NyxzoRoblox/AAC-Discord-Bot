# Tampered Bot (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Tampered_Bot)

enemy = {
    "name": "Tampered Bot",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Tampered_Bot",
    "caption": "EXTERMINATE. EXTERMINATE.",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - A Dwarven Engineer",
    "enemy_type": "Construct",
    "hp": {
        "solo": "30",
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
    "drops": ["Metal Scrap", "Stray Wires", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Slay the Intruders",
            "damage": "6.7 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Flaming Exodus",
            "damage": "7",
            "type": "Fire",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Burn (3)\nSelf Effects: Steam (3)",
        },
        {
            "name": "Winding Doom",
            "damage": "2.2 * 11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "4",
            "effects": "Self Effects: Steam (?)",
        },
    ],
}
