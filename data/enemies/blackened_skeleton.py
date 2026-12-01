# Blackened Skeleton (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Blackened_Skeleton)

enemy = {
    "name": "Blackened Skeleton",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Blackened_Skeleton",
    "caption": "Side Character moment.",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Area Boss",
        },
    ],
    "location": "Dungeon - Boss Summon",
    "enemy_type": "Skeletal",
    "hp": {
        "solo": "26",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "0",
    "dodge_chance": "Cannot Dodge",
    "block_chance": "Cannot Block",
    "crit_chance": "10%",
    "crit_damage": "130%",
    "energy_gain": "25%",
    "drops": ["Bone Fragment (Guaranteed)"],
    "passives": [],
    "moves": [
        {
            "name": "Baneblade",
            "damage": "4",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Banefire - 1",
        },
        {
            "name": "Plague Blast",
            "damage": "6",
            "type": "Poison",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "3",
            "effects": "Poison - 1",
        },
        {
            "name": "Lordsworn Lifedrinker",
            "damage": "8",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "5",
            "effects": "Vulnerable - 3, Banefire - 3",
        },
    ],
}
