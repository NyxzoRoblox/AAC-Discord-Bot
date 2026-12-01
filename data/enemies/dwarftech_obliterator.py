# Dwarftech Obliterator (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Dwarftech_Obliterator)

enemy = {
    "name": "Dwarftech Obliterator",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Dwarftech_Obliterator",
    "caption": "ARTILJERIJA!",
    "roles": [
        {
            "area": "Mines",
            "role": "Trainer",
        },
    ],
    "location": "Mines - A Kobold Inventor",
    "enemy_type": "Construct",
    "hp": {
        "solo": "75-93",
        "duo": "105-130",
        "trio": "135-167",
        "quad": "165-205",
        "squad": "195-242",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Gold: 0", "XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Heated Slug",
            "damage": "6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn (1)",
        },
        {
            "name": "Artillery Bombardment",
            "damage": "4 * 3",
            "type": "Fire",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "5",
            "notes": "Burn (1) per hit",
        },
        {
            "name": "Underking's Wrath",
            "damage": "32",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "4",
            "cooldown": "5",
            "notes": "Burn (4), Steam (5) to yourself\nUndodgeable",
        },
    ],
}
