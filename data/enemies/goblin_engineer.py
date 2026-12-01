# Goblin Engineer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin_Engineer)

enemy = {
    "name": "Goblin Engineer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin_Engineer",
    "caption": "This is just a mechanic with firecrackers.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "?, Small",
    "hp": {
        "solo": "22",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "7",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Cloth", "Leather Scrap", "Metal Scrap", "Goblin Ear", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Wrench Work",
            "damage": "4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Fire Bomb",
            "damage": "3.5",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "5",
            "effects": "Burn (1)",
        },
        {
            "name": "Electro Bomb",
            "damage": "7",
            "type": "Lightning",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "5",
            "notes": "Stunned (1), Crippled (1)",
        },
    ],
}
