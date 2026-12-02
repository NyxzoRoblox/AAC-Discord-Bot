# Grandma's House (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Grandma's_House)

encounter = {
    "name": "Grandma's House",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Grandma's_House",
    "description": "You encounter a little house up ahead. Upon investigating, a nice, elderly woman walks out and invites your party inside for some sweets. What do you do?",
    "choices": [
        {
            "text": "Kindly reject the grandma's offer for sweets",
            "outcome": "You leave the encounter and walk away",
            "choices": [],
        },
        {
            "text": "Decide to beat up the old lady",
            "outcome": "Initiate Combat: Grandma",
            "choices": [],
        },
        {
            "text": "Accept the grandma's invitation for sweets.",
            "outcome": "You accept the offer and she invites you in. Inside, there is a table with a basket of sweets. The old lady compels you to take one and eat it. What do you do?",
            "choices": [
                {
                    "text": "On second thought, reject the grandma's offer for sweets.",
                    "outcome": "You leave the encounter and walk away.",
                    "choices": [],
                },
                {
                    "text": "Is something off here? Attack the old lady",
                    "outcome": "Initiate Combat: Grandma",
                    "choices": [],
                },
                {
                    "text": "Walk towards the sweet basket",
                    "outcome": "You walk towards the sweet basket. What do you do?",
                    "choices": [
                        {
                            "text": "Pick up a sweet and eat it (random effect)",
                            "outcome": "Random effect from the list below",
                            "choices": [],
                        },
                        {
                            "text": "Suppress the urge to eat a sweet",
                            "outcome": "You leave the encounter and walk away",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
