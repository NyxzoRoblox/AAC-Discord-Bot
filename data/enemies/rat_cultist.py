# Rat Cultist (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Rat_Cultist)

enemy = {
    "name": "Rat Cultist",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Rat_Cultist",
    "caption": "Certified spammer",
    "roles": [
        {
            "area": "Sewers",
            "role": "Other Enemy",
        },
    ],
    "location": "Sewers - Cult Ritual",
    "enemy_type": "?",
    "hp": {
        "solo": "80",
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
    "drops": ["Devoted Soul", "Gold: 9", "XP: 0"],
    "passives": [
        {
            "name": "Devoted Cultist",
            "description": "Take 0.2x damage from all sources and deal 10% more damage for every other ally in combat.",
        },
    ],
    "moves": [
        {
            "name": "Flickering Chaos",
            "damage": "9",
            "type": "Physical",
            "target": "Single Enemy",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn (1)\nBleed (1)",
        },
        {
            "name": "Summon Underling",
            "type": "Summon",
            "target": "Summon",
            "energy": "2",
            "cooldown": "?",
            "effects": "Summons a Follower",
        },
        {
            "name": "Dark Communion",
            "type": "Status",
            "target": "Self",
            "energy": "2",
            "cooldown": "?",
            "effects": "Call to Chaos (2)\nUnlocks the Ultimate Rat Beam.",
        },
        {
            "name": "Ultimate Rat Beam",
            "damage": "30",
            "type": "Acid",
            "target": "All Enemies",
            "energy": "0",
            "cooldown": "0",
            "effects": "Burn (2)\nFractured (2)\nPoison (2)\nToxin X",
        },
    ],
}
