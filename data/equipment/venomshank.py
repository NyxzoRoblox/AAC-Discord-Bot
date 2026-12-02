# Venomshank (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#Venomshank)

equipment = {
    "name": "Venomshank",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#Venomshank",
    "categories": ["Swords"],
    "sell_price": "25 Gold",
    "stats": ["15 STR", "10 DEX", "5% Crit Chance", "5% Crit Damage"],
    "obtaining": [
        "Linked Destiny (Sewer Final Boss)",
        "Defeat the Sewer Final Boss with Linked Sword equipped. It will be added into your inventory after the last dialogue.",
    ],
    "abilities": [
        {
            "name": "Injection",
            "stats": [
                "Energy: 3 | Cooldown: 6 | Type: Poison",
                "Damage: 11 | STR 0.02 DEX 0.02",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["3 Toxin X", "2 Poison", "8% MaxHPDamage"],
        },
    ],
    "passives": [
        {
            "name": "Venomshank",
            "effect": "Applies Poison on the target on hit.",
        },
    ],
}
