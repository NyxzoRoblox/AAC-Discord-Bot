# Spidatron (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Spidatron)

enemy = {
    "name": "Spidatron",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Spidatron",
    "caption": "It's a spider. You just don't believe it yet.",
    "roles": [
        {
            "area": "Mines",
            "role": "Normal Enemy",
        },
    ],
    "location": "Mines - Normal Encounters",
    "enemy_type": "Construct, Pyrrhite",
    "hp": {
        "solo": "12-15",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "4",
    "dodge_chance": "5%",
    "block_chance": "Can't Block",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "?",
    "drops": ["33.3% Metal Scrap", "33.3% Stray Wires", "33.3% Pyrrhite Bar", "Gold: 0", "XP: 10"],
    "passives": [],
    "moves": [
        {
            "name": "Metallic Shredding",
            "damage": "3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed - 1",
        },
        {
            "name": "Bombardment",
            "damage": "2*3",
            "type": "Fire",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Burn - 1 / Steam - 1 (Self)",
        },
    ],
}
