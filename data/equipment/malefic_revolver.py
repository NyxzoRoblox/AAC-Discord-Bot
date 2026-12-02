# Malefic Revolver (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Equipment#MaleficRevolver)

equipment = {
    "name": "Malefic Revolver",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Equipment#MaleficRevolver",
    "categories": ["Pistols"],
    "sell_price": "0 Gold",
    "stats": ["12 DEX", "-5 CON", "14 INT", "5% Crit Chance"],
    "obtaining": ["Free Soul (Nyvari Outlaw)"],
    "abilities": [
        {
            "name": "Afflicted Bullet",
            "stats": [
                "Energy: 2 | Cooldown: 5 | Type: Dark",
                "Damage: 10 | INT 0.025 DEX 0.015",
                "Dodgeable/Blockable/Missable",
            ],
            "effects": ["2 Weakened Soul", "3 Poison", "3 Toxin X", "Deals 15% more Crit Damage"],
        },
    ],
    "passives": [
        {
            "name": "Transfigured Bullets",
            "effect": "Your Fire ability deals Dark damage and now scales with 2% INT.",
        },
    ],
}
