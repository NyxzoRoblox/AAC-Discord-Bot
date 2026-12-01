# Rat (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rat)

enemy = {
    "name": "Rat",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rat",
    "caption": "why does he have a health bar",
    "roles": [
        {
            "area": "Forest",
            "role": "Normal Enemy",
        },
    ],
    "location": "Forest - Normal Encounters",
    "enemy_type": ", Small",
    "hp": {
        "solo": "5-9",
        "duo": "7-11",
        "trio": "12-15",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "1-4",
    "dodge_chance": "Can Dodge",
    "block_chance": "Cannot Block",
    "crit_chance": "?",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": ["62.5% Rat Hide", "37.5% Rat Eye", "Gold: 3-7", "XP: 7"],
    "passives": [],
    "moves": [
        {
            "name": "Gnaw",
            "damage": "2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Rat Flip",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "Vulnerable - 1",
        },
    ],
}
