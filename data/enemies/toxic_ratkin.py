# Toxic Ratkin (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Toxic_Ratkin)

enemy = {
    "name": "Toxic Ratkin",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Toxic_Ratkin",
    "caption": "Average Tweaker in New York",
    "roles": [
        {
            "area": "Sewers",
            "role": "Normal Enemy",
        },
    ],
    "location": "Sewers - Normal Encounters",
    "enemy_type": "Mutated",
    "hp": {
        "solo": "39-41",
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
    "drops": ["Toxic Claw", "Mutated Rat Eye", "Mutated Rat Hide", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Toxic Slash",
            "damage": "?",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X - 1",
        },
        {
            "name": "Twitchy Assault",
            "damage": "? * 6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Toxin X - 1 (per hit)",
        },
    ],
}
