# City Vagrant (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/City_Vagrant)

enemy = {
    "name": "City Vagrant",
    "url": "https://anaveragecampaign.miraheze.org/wiki/City_Vagrant",
    "caption": "literally just a beggar",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Normal Enemy",
        },
    ],
    "location": "Timestream - The Empire",
    "enemy_type": "?",
    "hp": {
        "solo": "15-17",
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
    "drops": ["Metal Scrap", "Leather Scrap", "Gold: 5 XP: 0"],
    "passives": [],
    "moves": [
        {
            "name": "Left Hook",
            "damage": "3",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)",
        },
        {
            "name": "Flimsy Combo",
            "damage": "5 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "3",
            "effects": "Crippled (2) per hit.",
        },
    ],
}
