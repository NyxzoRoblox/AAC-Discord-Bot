# Kobold Assassin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Kobold_Assassin)

enemy = {
    "name": "Kobold Assassin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Kobold_Assassin",
    "caption": "Dollar store Goblin.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "Draconic",
    "hp": {
        "solo": "28-33",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "6-9",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Dragonite Chip", "Red Scale", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Scaled Stab",
            "damage": "4.2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed - 1",
        },
        {
            "name": "Ripper Assault",
            "damage": "7*2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "?",
            "effects": "Bleed - 1*2",
        },
        {
            "name": "Spew Flame",
            "damage": "?",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Fire - 3",
        },
    ],
}
