# Hearth Crucible Golem (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Hearth_Crucible_Golem)

enemy = {
    "name": "Hearth Crucible Golem",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Hearth_Crucible_Golem",
    "caption": "I have a solution to your health bar",
    "roles": [
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Mines - Normal Encounters",
    "enemy_type": "Construct, Pyrrhite",
    "hp": {
        "solo": "32-35",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "4",
    "dodge_chance": "Can't dodge",
    "block_chance": "20%",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Pyrrhite Bar", "Metal Scrap", "Vial of Oil", "Stray Wires", "Gold: 12-18", "XP: 23"],
    "passives": [],
    "moves": [
        {
            "name": "Molten Clobber",
            "damage": "7",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn - 1 / Steam - 2 (Self)",
        },
        {
            "name": "Disregard",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "5",
            "effects": "Crippled - 3 / Steam - 3 (Self)",
        },
        {
            "name": "Crucible Obliteration",
            "damage": "13",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "6",
            "effects": "Stun - 1 / Steam - 4 (Self)",
        },
    ],
}
