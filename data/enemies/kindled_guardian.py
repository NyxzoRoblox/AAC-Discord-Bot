# Kindled Guardian (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Kindled_Guardian)

enemy = {
    "name": "Kindled Guardian",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Kindled_Guardian",
    "roles": [
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Mines - Normal Encounters",
    "enemy_type": "Construct, Pyrrhite",
    "hp": {
        "solo": "25-27",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "4",
    "dodge_chance": "Can't dodge",
    "block_chance": "20%",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": [
        "25% Stray Wires",
        "25% Metal Scrap",
        "25% Pyrrhite Bar",
        "25% Vial of Oil",
        "Gold: 8-12",
        "XP: ?",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Chop Combo",
            "damage": "4*2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Hearthflame",
            "damage": "8",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "2",
            "effects": "Burn - 2 / Steam - 2 (Self)",
        },
        {
            "name": "Warblade Spin",
            "damage": "2*11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "4",
            "effects": "Steam - 1/2 per hit.",
        },
    ],
}
