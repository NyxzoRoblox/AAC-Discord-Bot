# Cave Bat (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Cave_Bat)

enemy = {
    "name": "Cave Bat",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Cave_Bat",
    "caption": "They are delicious!",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - Dark Passages Encounter",
    "enemy_type": "Nocturnal",
    "hp": {
        "solo": "23",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bat Wing", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Cave Claws",
            "damage": "4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Rabid Bite",
            "damage": "6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (3)\nBleed (3)",
        },
        {
            "name": "Sonic Scream",
            "damage": "6",
            "type": "Thunder",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "3",
            "effects": "Deafened (2)",
        },
    ],
}
