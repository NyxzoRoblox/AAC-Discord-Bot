# Nyvari outlaw (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Nyvari_Outlaw)

encounter = {
    "name": "Nyvari outlaw",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Nyvari_Outlaw",
    "description": "In the dark corner of the dungeon, you spy a small camp housing a rogue Nyvari, you recognize her from the wanted poster...",
    "choices": [
        {
            "text": "Raphne! We've come for you!",
            "outcome": "The outlaw leaps up, standing to attention and turning to you, \"YOU AIN'T TAKING IT FROM ME!\" she shouts brandishing the artifact she stole.",
            "choices": [
                {
                    "text": "Face the Outlaw.",
                    "outcome": "Initiate Combat: Raphne, Relic Thief",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Flee.",
            "outcome": "Encounter ends.",
            "choices": [],
        },
    ],
}
