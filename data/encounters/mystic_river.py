# Mystic River (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Mystic_River)

encounter = {
    "name": "Mystic River",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Mystic_River",
    "description": "Up ahead there seems to be a river teeming with magical energy. What do you do?",
    "choices": [
        {
            "text": "Disregard the river entirely.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Decide to take a break at the river.",
            "outcome": "As you walk up to the river, you can feel yourself relaxing as you take in the scenery. It's eerily calm here yet you sense no danger. This seems like a good place for a short break. What do you do?",
            "choices": [
                {
                    "text": "Go for a swim in the river",
                    "outcome": "After your break, you feel relaxed and more ready than ever. Back to the adventure! Full Heal",
                    "choices": [],
                },
                {
                    "text": "Scoop water from the river",
                    "outcome": "Gain 1x Vial of Magical Water",
                    "choices": [],
                },
                {
                    "text": "Forage around the river",
                    "outcome": "Gain: 3x Fluorescent Flower 3x Carp / 2x Red Flower 1x Slime Chunk",
                    "choices": [],
                },
            ],
        },
    ],
}
