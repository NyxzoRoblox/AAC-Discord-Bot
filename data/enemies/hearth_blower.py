# Hearth Blower (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Hearth_Blower)

enemy = {
    "name": "Hearth Blower",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Hearth_Blower",
    "caption": "Let me cook bro.",
    "roles": [
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Mines - Normal Encounters",
    "enemy_type": "Construct, Pyrrhite",
    "hp": {
        "solo": "22-24",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "4",
    "dodge_chance": "Can't Dodge",
    "block_chance": "Can't Block",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": [
        "Metal Scrap",
        "Pyrrhite Bar",
        "Stray Wires",
        "Black Powder",
        "Vial of Oil",
        "Gold: 8-12",
        "XP: 14",
    ],
    "passives": [],
    "moves": [
        {
            "name": "Launch Flame",
            "damage": "3",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn - 1 / Steam - 2 (Self)",
        },
        {
            "name": "Living Flame Expulsion",
            "damage": "2*4",
            "type": "Fire",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "6",
            "effects": "Burn - 1 / Steam - 2",
            "notes": "*The damage dealt by this move is not affected by Steam.",
        },
    ],
}
