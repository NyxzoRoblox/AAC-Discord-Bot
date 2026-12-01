# Dwarven Skeleton (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Dwarven_Skeleton)

enemy = {
    "name": "Dwarven Skeleton",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Dwarven_Skeleton",
    "caption": "Welcome to the underground, how was the fall",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - A Dark Tomb",
    "enemy_type": "Skeletal, Small",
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
    "drops": ["Bone Fragments", "Metal Scrap", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Bone Claw",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Funny Bone",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Fear (1)",
        },
    ],
}
