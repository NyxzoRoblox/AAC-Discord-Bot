# Nature Tome (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#NatureTome)

equipment = {
    "name": "Nature Tome",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#NatureTome",
    "categories": ["Tomes"],
    "sell_price": "20 Gold",
    "stats": ["3 DEX", "9 FTH", "5% Outgoing Healing"],
    "obtaining": ["10x Leaves", "3x Cloth", "Wanderer's Wares"],
    "abilities": [
        {
            "name": "Summon Bunny",
            "stats": [
                "Summons Bunny that scales with your FTH.",
                "Energy: 1 | Cooldown: 5",
                "HP: 6 | FTH 0.02",
            ],
            "effects": ["-"],
        },
        {
            "name": "Nibble",
            "stats": ["Energy: 0 | Cooldown: 0 | Type: Physical", "Damage: 2 | FTH 0.025"],
            "effects": ["None."],
        },
        {
            "name": "Morale Boost",
            "stats": ["Energy: 1 | Cooldown: 3 | Type: AoE Heal", "Heal: 1.5x4 | None."],
            "effects": ["None."],
        },
    ],
    "passives": [],
}
