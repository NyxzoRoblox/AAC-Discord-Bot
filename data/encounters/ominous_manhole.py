# Ominous Manhole (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Ominous_Manhole)

encounter = {
    "name": "Ominous Manhole",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Ominous_Manhole",
    "description": "You spot a manhole tucked away in this corner. It exhumes a strange green glow..",
    "choices": [
        {
            "text": "Lift up the manhole and enter.",
            "outcome": "The inside of the sewers is filled with many tunnels and vast waterways. There's a man laid up against the far wall",
            "choices": [
                {
                    "text": "Approach",
                    "outcome": "Proceed into the sewers",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Back away from the manhole slowly.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
