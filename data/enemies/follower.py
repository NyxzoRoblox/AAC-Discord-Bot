# Follower (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Follower)

enemy = {
    "name": "Follower",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Follower",
    "caption": "Sacrifices himself to heal 2 hp",
    "roles": [
        {
            "area": "Sewers",
            "role": "Other Enemy",
        },
    ],
    "location": "Sewers - Cult Ritual",
    "enemy_type": "?",
    "hp": {
        "solo": "35",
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
    "drops": ["Ray Eye", "Rat Hide", "Gold: 7", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Ratling Punch",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Willing Sacrifice",
            "damage": "35+",
            "type": "Healing",
            "target": "All Allies",
            "energy": "2",
            "cooldown": "?",
            "effects": "All MaxHP is taken as true damage.",
        },
    ],
}
