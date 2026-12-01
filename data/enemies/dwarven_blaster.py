# Dwarven Blaster (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Dwarven_Blaster)

enemy = {
    "name": "Dwarven Blaster",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Dwarven_Blaster",
    "caption": "BOOM! You're on fire now.",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "Forest - Elven Camp\nMines - A Dwarven Engineer\nMines - A Kobold Uprising",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "15-16",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1-4",
    "dodge_chance": "0%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Pyrrhite Bar", "Metal Scrap", "Cloth", "Gold: 13-19", "XP: 13"],
    "passives": [],
    "moves": [
        {
            "name": "Fire Blunderbuss",
            "damage": "7",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn (1)",
        },
        {
            "name": "Fire Bomb",
            "damage": "3.5",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "?",
            "effects": "Burn (1)",
        },
    ],
}
