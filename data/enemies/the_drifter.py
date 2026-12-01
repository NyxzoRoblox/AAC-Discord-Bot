# The Drifter (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Drifter)

enemy = {
    "name": "The Drifter",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Drifter",
    "caption": "Howdy partner.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Trainer",
        },
    ],
    "location": "Dungeon - A Lone Drifter",
    "enemy_type": "?",
    "hp": {
        "solo": "80",
        "duo": "136",
        "trio": "192",
        "quad": "248",
        "squad": "304",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Solitary Soul", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Fire",
            "damage": "6.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Pocket Sand",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "3",
            "effects": "Blinded (4)",
        },
        {
            "name": "Draw",
            "damage": "9 * 3",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "6",
        },
    ],
}
