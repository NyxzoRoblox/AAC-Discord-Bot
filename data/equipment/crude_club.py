# Crude Club (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#CrudeClub)

equipment = {
    "name": "Crude Club",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#CrudeClub",
    "categories": ["Greatswords"],
    "sell_price": "0 Gold",
    "stats": ["12 STR", "6 CON"],
    "obtaining": ["Gladiatorial Soul (A Peculiar Camp)"],
    "abilities": [
        {
            "name": "Summon Adoring Fan",
            "stats": [
                "Summons Adoring Fan that scales with your STR and DEX.",
                "Energy: 1 | Cooldown: 10",
                "HP: 12 | STR 0.0075",
            ],
            "effects": ["-"],
        },
        {
            "name": "Tiny Strike",
            "stats": ["Energy: 0 | Cooldown: 0 | Type: Physical", "Damage: 4.5 | STR 0.015 DEX 0.0075"],
            "effects": ["None."],
        },
        {
            "name": "Rally",
            "stats": ["Energy: 3 | Cooldown: 6 | AoE Buff"],
            "effects": ["3 Rallied"],
        },
        {
            "name": "Admire",
            "stats": ["Energy: 1 | Cooldown: 4 | 1-Target Heal", "Heal: 6.5x2 | MaxHP 0.015"],
            "effects": ["None."],
        },
    ],
    "passives": [],
}
