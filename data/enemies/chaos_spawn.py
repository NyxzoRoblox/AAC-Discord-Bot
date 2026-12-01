# Chaos Spawn (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Chaos_Spawn)

enemy = {
    "name": "Chaos Spawn",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Chaos_Spawn",
    "caption": "Wants a hug",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream",
    "enemy_type": "?",
    "hp": {
        "solo": "6-7",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "5-8",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["100% 2 x Chaos Goop", "Gold: 7", "XP: 8"],
    "passives": [],
    "moves": [
        {
            "name": "Ball of Black",
            "damage": "2.5",
            "type": "Dark",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Crippled (1), Vulnerable (1)",
        },
    ],
}
