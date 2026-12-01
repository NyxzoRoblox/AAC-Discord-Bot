# Slayer Captain Thorgrim Ironhammer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Slayer_Captain_Thorgrim_Ironhammer)

enemy = {
    "name": "Slayer Captain Thorgrim Ironhammer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Slayer_Captain_Thorgrim_Ironhammer",
    "caption": "“Bro settled the grudge with arson”",
    "roles": [
        {
            "area": "Mines",
            "role": "Trainer",
        },
    ],
    "location": "Mines - A Dwarven Slayer",
    "enemy_type": "?",
    "hp": {
        "solo": "140",
        "duo": "238",
        "trio": "336",
        "quad": "434",
        "squad": "532",
    },
    "initiative": "?",
    "dodge_chance": "10%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bellowing Soul", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Slaying",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Mountain's Justice",
            "damage": "16",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
        },
        {
            "name": "The Grudge Settler",
            "damage": "26",
            "type": "Fire",
            "target": "Single Enemy",
            "energy": "4",
            "cooldown": "5",
            "effects": "Grudge (3), Burn (2), Scorched (3), Steam (4) to yourself",
        },
    ],
}
