# Strange Phantom (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Strange_Phantom)

enemy = {
    "name": "Strange Phantom",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Strange_Phantom",
    "caption": "Who are you gonna call? The ghost busters?",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Trainer",
        },
    ],
    "location": "Dungeon - An Ominous Cliff",
    "enemy_type": "Ethereal",
    "hp": {
        "solo": "17-20",
        "duo": "24-28",
        "trio": "31-36",
        "quad": "37-44",
        "squad": "44-52",
    },
    "initiative": "?",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Fluorescent Flower", "Ectoplasm", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Ghostly Swipe",
            "damage": "5",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Crippled (2)",
        },
        {
            "name": "Phantasmal Killer",
            "damage": "14",
            "type": "Psychic",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "0(?)",
            "effects": "Fear (1), Vulnerable (3)",
            "notes": "Undodgeable\nUnblockable",
        },
    ],
}
