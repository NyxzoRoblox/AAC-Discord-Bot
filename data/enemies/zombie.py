# Zombie (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Zombie)

enemy = {
    "name": "Zombie",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Zombie",
    "caption": "“Zombie villager just breaks the door.\"",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters\nA Travelling Necromancer",
    "enemy_type": "Undead",
    "hp": {
        "solo": "36-38",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1-6",
    "dodge_chance": "?",
    "block_chance": "Cannot Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "0%",
    "drops": ["Cloth", "Leather Scrap", "Metal Scrap", "Bone Fragments", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Swipe",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Infected Bite",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Poison (4)",
        },
        {
            "name": "Smash",
            "damage": "10",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "?",
            "effects": "Stunned (1)",
        },
    ],
}
