# Baby (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Baby)

enemy = {
    "name": "Baby",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Baby",
    "caption": "googoo dah dah\n\"世界を断ち切る斬撃 Chaos Cut End.\"",
    "roles": [
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
        {
            "area": "Dungeon",
            "role": "Mini-Boss",
        },
    ],
    "location": "Dungeon - A Strange Aura",
    "enemy_type": "Chaos",
    "hp": {
        "solo": "169",
        "duo": "287",
        "trio": "406",
        "quad": "524",
        "squad": "642",
    },
    "initiative": "6-9",
    "dodge_chance": "?",
    "block_chance": "?",
    "crit_chance": "?",
    "crit_damage": "?",
    "energy_gain": "25%",
    "drops": ["Chaotic Soul", "Gold: 90", "XP: 270"],
    "passives": [
        {
            "name": "Impure Being",
            "description": "Most effects afflicted on this entity are replicated back to all players. This entity can dodge undodgeable attacks. See Impure Being.",
        },
    ],
    "moves": [
        {
            "name": "Chaos Beam",
            "damage": "5 * (Number of enemies)",
            "type": "Chaos",
            "target": "Single Enemy/Random Targets",
            "energy": "0",
            "cooldown": "0",
            "effects": "Bleed (1)\nVoidblaze (1)\nVulnerable (1)\nPoison (1)\nRandom",
        },
        {
            "name": "Chaos Cut End",
            "damage": "67",
            "type": "Chaos",
            "target": "All Enemies",
            "energy": "1",
            "cooldown": "6",
            "effects": "Bleed (3)\nUndodgeable\nUnmissable",
            "notes": "Always used on the first turn and every 6 turns.",
        },
        {
            "name": "True Incineration",
            "damage": "25",
            "type": "Fire",
            "target": "All Enemies",
            "energy": "2",
            "cooldown": "4",
            "effects": "Burn (3)\nUndodgeable\nUnmissable",
        },
        {
            "name": "First Flash Obliteration Beam",
            "damage": "35",
            "type": "Chaos",
            "target": "Single Enemy",
            "energy": "3",
            "cooldown": "0",
            "effects": "Deals 20% max HP damage. Gain Overloaded (3) and 1 Energy if an enemy is killed.\nUndodgeable\nUnmissable",
        },
    ],
}
