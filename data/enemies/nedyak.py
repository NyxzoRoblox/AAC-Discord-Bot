# Nedyak (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Nedyak)

enemy = {
    "name": "Nedyak",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Nedyak",
    "caption": "Doom WHAT DO YOU MEAN DOOM!",
    "roles": [
        {
            "area": "Forest",
            "role": "Other Enemy",
        },
    ],
    "location": "?",
    "enemy_type": "?",
    "hp": {
        "solo": "60",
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
    "energy_gain": "20%",
    "drops": ["Changeling Soul", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Dark Foretelling",
            "target": "All Enemies",
            "energy": "0",
            "cooldown": "0",
        },
        {
            "name": "Dark Bolt",
            "damage": "8.5",
            "type": "Void",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Applies Voidblaze (2)",
        },
        {
            "name": "Curse Flux",
            "damage": "15",
            "type": "Dark",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "?",
            "effects": "Applies Crippled (4) and Vulnerable (3)",
        },
        {
            "name": "Beckon the Void",
            "type": "Summon",
            "target": "Self",
            "energy": "5",
            "cooldown": "?",
            "effects": "Summons a Void Being",
        },
    ],
}
