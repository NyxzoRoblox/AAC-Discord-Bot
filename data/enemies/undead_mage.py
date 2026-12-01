# Undead Mage (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Undead_Mage)

enemy = {
    "name": "Undead Mage",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Undead_Mage",
    "caption": "Will be the death of you",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "Skeletal",
    "hp": {
        "solo": "28-34",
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
    "drops": [
        "Ectoplasm",
        "Imbued Cloth",
        "Mysterious Key",
        "Spell Scroll: Necrotic Cloud",
        "Gold:",
        "XP:",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Death Bolt",
            "damage": "3.4",
            "type": "Necrotic",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison - 1",
        },
        {
            "name": "Necrotic Cloud",
            "damage": "? x 3",
            "type": "Necrotic",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "6",
            "effects": "Poison - 2",
            "notes": "Undodgeable",
        },
    ],
}
