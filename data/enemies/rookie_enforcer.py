# Rookie Enforcer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rookie_Enforcer)

enemy = {
    "name": "Rookie Enforcer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rookie_Enforcer",
    "caption": "enforces you",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Thieves Den",
    "enemy_type": "?",
    "hp": {
        "solo": "17-19",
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
    "drops": ["Metal Scrap", "Leather Scrap", "Cloth", "Gold: 10", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Enforce the Code",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Makeshift Bomb",
            "damage": "4",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Burn (1)",
        },
        {
            "name": "Brush Up",
            "damage": "9.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "5",
            "effects": "Vulnerable (2), Crippled (3)",
        },
    ],
}
