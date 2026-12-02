# Gravestone Style (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#GravestoneStyle)

equipment = {
    "name": "Gravestone Style",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#GravestoneStyle",
    "categories": ["Fists"],
    "sell_price": "0 Gold",
    "stats": ["15 STR", "15 DEX", "8 CON"],
    "obtaining": ["Master's Giftbox (The Master)"],
    "abilities": [
        {
            "name": "Tombstone",
            "stats": [
                "Energy: 4 | Cooldown: 6 | Type: Physical",
                "Damage: 22 | STR 0.025",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["on kill grants 4 Psyched Up", "Deals 15% of the target's missing HP"],
        },
        {
            "name": "Ever Reliable",
            "stats": [
                "Energy: 2 | Cooldown: 4 | Type: Physical",
                "Damage: 4.5x3 | DEX 0.0225 STR 0.015",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["1 Crippled per hit", "1 Vulnerable per hit"],
        },
    ],
    "passives": [],
}
