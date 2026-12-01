# Rock Golem Alpha (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rock_Golem_Alpha)

enemy = {
    "name": "Rock Golem Alpha",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rock_Golem_Alpha",
    "caption": "ÜN ÜN ÜN 𓀂𓀇𓀉𓀍𓀠𓁀𓁂𓀱𓁉𓀿𓀪𓁶𓂧𓂮\nÜN ÜN ÜN",
    "roles": [
        {
            "area": "Mines",
            "role": "Other Enemy",
        },
    ],
    "location": "Mines - Strange Rocks",
    "enemy_type": "?",
    "hp": {
        "solo": "30-33",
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
    "drops": ["Golem Heart", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Thunderclap",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Ground Slam",
            "damage": "11",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "6",
            "effects": "Crippled (3)",
        },
        {
            "name": "Unstoppable Force",
            "damage": "12",
            "type": "Physical",
            "target": "All Enemies",
            "energy": "3",
            "cooldown": "5",
            "effects": "Stunned (1)\nFractured (1)\nUndodgeable\nUnblockable",
        },
    ],
}
