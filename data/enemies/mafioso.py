# Mafioso (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Mafioso)

enemy = {
    "name": "Mafioso",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Mafioso",
    "caption": "Why is the Italian mafia in my fantasy game?",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Other Enemy",
        },
    ],
    "location": "Dungeon - The Den",
    "enemy_type": "?",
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
    "drops": ["Metal Scrap", "Stylish Hat", "Gold: 34", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Single Shot",
            "damage": "6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Rapid Fire",
            "damage": "4 * 4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
        },
    ],
}
