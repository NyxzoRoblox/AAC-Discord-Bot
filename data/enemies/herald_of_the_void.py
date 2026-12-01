# Herald of The Void (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Herald_of_The_Void)

enemy = {
    "name": "Herald of The Void",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Herald_of_The_Void",
    "caption": "A face only a mother could love",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
    ],
    "location": "Dungeon - Portal in the Dungeon",
    "enemy_type": "Voidbeing",
    "hp": {
        "solo": "200",
        "duo": "340",
        "trio": "480",
        "quad": "620",
        "squad": "760",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Invader's Soul", "Gold: 44", "XP: 240"],
    "passives": [
        {
            "name": "Cannot Miss",
            "description": "This unit cannot miss.",
        },
    ],
    "moves": [
        {
            "name": "Flame of Invasion",
            "damage": "5% CurrentHP (4 minimum)",
            "type": "Void",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Voidblaze (2)",
        },
        {
            "name": "Void Inferno",
            "damage": "5% CurrentHP (10 minimum)",
            "type": "Void",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "3",
            "effects": "Voidblaze (2)",
        },
        {
            "name": "Consumption",
            "damage": "?% of Missing HP * 4 (2 minimum)",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "1",
            "cooldown": "4",
            "effects": "100% Lifesteal\nBleed (1) per hit\nSelf Effects: Energized (1) on kill\nUndodgeable",
        },
        {
            "name": "Engulfing Laser",
            "damage": "10% MaxHP (20 minimum)",
            "type": "Void",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "0",
            "effects": "Voidblaze (3)\nFractured (3)\nUndodgeable\nUnblockable",
        },
    ],
}
