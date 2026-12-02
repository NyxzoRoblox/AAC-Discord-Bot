# A Meditating Man (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Meditating_Man)

encounter = {
    "name": "A Meditating Man",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Meditating_Man",
    "description": "You spy a man sitting before the river, he seems to be deep in thought. What will you do?",
    "choices": [
        {
            "text": "Interrupt his meditation and say hello.",
            "outcome": "\"Hello travelers... Have you come seeking to learn the way of the elementalist?\" The man says in a calm tone.",
            "choices": [
                {
                    "text": "An elementalist? What's that?",
                    "outcome": "\"Of course brother... Come forth I shall teach you the way\" The monk says, eager to begin lessons.",
                    "choices": [
                        {
                            "text": "Listen to his lecture.",
                            "outcome": "The man gives a long winded testimony about the importance of meditation.",
                            "choices": [
                                {
                                    "text": "Lay around, messing with meditation practices",
                                    "outcome": "The encounter ends. Permanently gain +2% Energy Gain.",
                                    "choices": [],
                                },
                                {
                                    "text": "Focus and adapt to his lesson on meditation",
                                    "outcome": "Unlocks the Elementalist subclass (Requires Brawler).",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "I wanna spar!",
                    "outcome": "\"So be it then. You aren't my first challenger, and will not be the last\".",
                    "choices": [
                        {
                            "text": "Face the monk",
                            "outcome": "Initiate Combat: Monk.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Not really, just a place to rest for a bit.",
                    "outcome": "\"Go ahead. You are free to do as you wish.\"",
                    "choices": [
                        {
                            "text": "Rest up for the time ahead",
                            "outcome": "Restores 40% Max HP.",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Avoid the strange man.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
