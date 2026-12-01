# Bandit (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Bandit)

enemy = {
    "name": "Bandit",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Bandit",
    "caption": "Despite my literal name, i can't jug or rob you.",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "Forest - Normal Encounters\nTimestream - The Empire",
    "enemy_type": "?",
    "hp": {
        "solo": "14-15",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "3-6",
    "dodge_chance": "Can Dodge",
    "block_chance": "Cannot Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Leather Scrap", "Metal Scrap", "Cloth", "Gold: 3-19", "XP: 11-13"],
    "passives": [],
    "moves": [
        {
            "name": "Quick Slash",
            "damage": "3",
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
            "effects": "Burn - 1",
        },
        {
            "name": "Light Stab",
            "damage": "6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Bleed - 2",
        },
    ],
}
