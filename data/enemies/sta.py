# Sta (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Duelist)

enemy = {
    "name": "Sta",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Duelist",
    "caption": "Ain't that a kick in the head?",
    "roles": [
        {
            "area": "Timestream Event",
            "role": "Area Boss",
        },
        {
            "area": "Timestream Entanglement One-Shot bosses",
            "role": "Boss",
        },
        {
            "area": "Timestream Entanglement One-Shot",
            "role": "Event Boss",
        },
    ],
    "location": "Event",
    "enemy_type": "?",
    "hp": {
        "solo": "70",
        "duo": "119",
        "trio": "168",
        "quad": "217",
        "squad": "266",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Rock Fragments", "Gold: ?", "XP: ?"],
    "passives": [
        {
            "name": "Immobile Guard",
            "description": "Takes 1.2x ranged and projectile damage but takes 0.5x melee and status damage.",
        },
    ],
    "moves": [
        {
            "name": "Kick",
            "damage": "12",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Fractured (2)",
        },
    ],
}
