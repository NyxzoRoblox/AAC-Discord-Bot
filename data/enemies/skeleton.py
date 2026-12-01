# Skeleton (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Skeleton)

enemy = {
    "name": "Skeleton",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Skeleton",
    "caption": "Bad to the bone.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
        {
            "area": "Sewers",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "Skeleton",
    "hp": {
        "solo": "28",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1",
    "dodge_chance": "?",
    "block_chance": "Cannot Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bone Fragment", "Cloth", "Metal Scrap", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Bone Claw",
            "damage": "4.2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Funny Bone",
            "damage": "?",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Fear - 1",
        },
    ],
}
