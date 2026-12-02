# Ancient Hero's Tome (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#AncientHerosTome)

equipment = {
    "name": "Ancient Hero's Tome",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#AncientHerosTome",
    "categories": ["Tomes"],
    "sell_price": "20 Gold",
    "stats": ["12 FTH", "15% Outgoing Healing"],
    "obtaining": ["1x Vial of Magical Water", "1x Dusty Tome"],
    "abilities": [
        {
            "name": "Summon Ancient Hero",
            "stats": [
                "Summons Hero that scales with your FTH.",
                "Energy: 2 | Cooldown: 999",
                "HP: 15 | FTH 0.0075",
            ],
            "effects": ["-"],
        },
        {
            "name": "Pride",
            "stats": ["Energy: 0 | Cooldown: 0 | Type: Force", "Damage: 5 | FTH 0.02"],
            "effects": ["None."],
        },
        {
            "name": "Wrath",
            "stats": ["Energy: 2 | Cooldown: 4 | Type: Holy", "Damage: 7x2 | FTH 0.015"],
            "effects": ["1 Holy Fire per hit"],
        },
        {
            "name": "Hero's Boon",
            "stats": ["Energy: 0 | Cooldown: 5 | 1-Target Heal", "Heal: 10 | MaxHP 0.0125"],
            "effects": ["None."],
        },
    ],
    "passives": [],
}
