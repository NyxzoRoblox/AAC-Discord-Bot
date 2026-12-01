# Vagrant (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Vagrant)

enemy = {
    "name": "Vagrant",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Vagrant",
    "caption": "fighting style is called “I need money”",
    "roles": [
        {
            "area": "Sewers",
            "role": "Normal Enemy",
        },
    ],
    "location": "Sewers - Normal Encounters",
    "enemy_type": "?",
    "hp": {
        "solo": "33",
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
    "drops": ["Leather Scrap", "Spare Change", "Metal Scrap", "Cloth", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Strong Left",
            "damage": "8.5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X (2)",
        },
        {
            "name": "Flimsy Burst",
            "damage": "8 * 2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "2",
            "effects": "Crippled (2) per hit",
        },
    ],
}
