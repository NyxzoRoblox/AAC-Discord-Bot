# Candied Rat (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Candied_Rat)

enemy = {
    "name": "Candied Rat",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Candied_Rat",
    "caption": "\"Meeska, Mooska, Candy now!\"",
    "roles": [
        {
            "area": "Hallow Street",
            "role": "Event / Special Enemy",
        },
    ],
    "location": "Hallow Street",
    "enemy_type": "Small",
    "hp": {
        "solo": "12",
        "duo": "17",
        "trio": "22",
        "quad": "26",
        "squad": "31",
    },
    "initiative": "2-5?",
    "dodge_chance": "10%",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Candy Corn", "Gold: 15-20", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Candied Nibble",
            "damage": "2.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Poison (1)",
        },
        {
            "name": "Sugar Blitz",
            "damage": "2.5 * 6",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "0",
            "effects": "None.",
        },
    ],
}
