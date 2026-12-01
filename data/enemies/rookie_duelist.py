# Rookie Duelist (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rookie_Duelist)

enemy = {
    "name": "Rookie Duelist",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rookie_Duelist",
    "caption": "shanks you",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - Thieves Den",
    "enemy_type": "?",
    "hp": {
        "solo": "15-17",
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
    "drops": ["Metal Scrap", "Leather Scrap", "Cloth", "Gold: 13", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Shanking",
            "damage": "4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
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
            "name": "Quiet Them",
            "damage": "9.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Bleed (2), Mortal Wound (1)",
        },
    ],
}
