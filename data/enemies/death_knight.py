# Death Knight (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Death_Knight)

enemy = {
    "name": "Death Knight",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Death_Knight",
    "caption": "...Warrior class stereotype on their side?",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Normal Enemy",
        },
    ],
    "location": "Dungeon - Normal Encounters",
    "enemy_type": "Undead",
    "hp": {
        "solo": "44",
        "duo": "?",
        "trio": "?",
        "quad": "?",
        "squad": "?",
    },
    "initiative": "3",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "?",
    "drops": ["Bone Fragments", "Cloth", "Leather Scrap", "Metal Scrap", "Gold:", "XP:"],
    "passives": [],
    "moves": [
        {
            "name": "Undertaker Swing",
            "damage": "4.2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Impale",
            "damage": "7*2",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "?",
            "effects": "Bleed - 1*2",
        },
    ],
}
