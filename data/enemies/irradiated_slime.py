# Irradiated Slime (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Irradiated_Slime)

enemy = {
    "name": "Irradiated Slime",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Irradiated_Slime",
    "caption": "Slime but irradiated, wow!",
    "roles": [
        {
            "area": "Sewers",
            "role": "Normal Enemy",
        },
    ],
    "location": "Sewers - Normal Encounters",
    "enemy_type": "?",
    "hp": {
        "solo": "41",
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
    "drops": ["Slime Chunk", "Irradiated Goop", "Gold: ?", "XP: ?"],
    "passives": [],
    "moves": [
        {
            "name": "Irradiated Spit",
            "damage": "8",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Toxin X (2)",
        },
        {
            "name": "Slime Devour",
            "damage": "3 * 4",
            "type": "Acid",
            "target": "Single Enemy",
            "energy": "2",
            "cooldown": "4",
            "effects": "Poison (1) per hit",
            "notes": "Undodgeable",
        },
    ],
}
