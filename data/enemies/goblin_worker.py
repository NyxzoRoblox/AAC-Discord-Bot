# Goblin Worker (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Goblin_Worker)

enemy = {
    "name": "Goblin Worker",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Goblin_Worker",
    "caption": "Pretty sure, this mine isn't OSHA compliant.",
    "roles": [
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Mines - Normal Encounters",
    "enemy_type": "Small",
    "hp": {
        "solo": "16-20",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "5",
    "dodge_chance": "10%",
    "block_chance": "20%",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": [
        "25% Cloth",
        "25% Leather Scrap",
        "25% Rock Fragments",
        "25% Metal Scrap",
        "Gold: 8-12",
        "XP: ?-20",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Chipping Swing",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Hit Big",
            "damage": "3*3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Vulnerable - 1 per hit.",
        },
    ],
}
