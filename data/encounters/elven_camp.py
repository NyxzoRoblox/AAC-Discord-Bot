# Elven Camp (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Elven_Camp)

encounter = {
    "name": "Elven Camp",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Elven_Camp",
    "description": "You find yourself face to face with a camp of elves. They appear to be living off the land if not only temporarily. What do you do?",
    "choices": [
        {
            "text": "Approach the Elves",
            "outcome": "The most outwardly confident of the elves approaches you. \"Hail! We've been searching for a party willing to represent us and Nythalia in a sort of... Wager, versus the dwarves in the mining camp not far from here.\"",
            "choices": [
                {
                    "text": "On me mother's uncle's brother's beard I shall not! (Dwarf)",
                    "outcome": "\"Psh, how typical. If you're done with your LITTLE outburst, then lets move on no?\" The elf says with a smug confidence that you could've seen coming a mile away.",
                    "choices": [
                        {
                            "text": "We aren't interested in helping elves!",
                            "outcome": "\"Hmph fine then I suppose, go on about your day then.\"",
                            "choices": [
                                {
                                    "text": "Leave the elves to their devices",
                                    "outcome": "Encounter ends.",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Face me ye WEE elves!",
                            "outcome": "Initiate Combat: Goldhand Elias, Ranger",
                            "choices": [],
                        },
                        {
                            "text": "Hmm, 'spose I can reconsider... A wager?",
                            "outcome": "Transition to A wager?",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "A wager?",
                    "outcome": "Transition to A wager?",
                    "choices": [],
                },
                {
                    "text": "Nythalia?",
                    "outcome": "\"Well yes, the homeland of the Elves of course, we have come from far away to these lands in search of adventure. A grand expidition is under way, and we are merely the beginning.\"",
                    "choices": [
                        {
                            "text": "A wager?",
                            "outcome": "Transition to A wager?",
                            "choices": [],
                        },
                        {
                            "text": "There will be no fighting today",
                            "outcome": "\"Hmph fine then I suppose, go on about your day then.\"",
                            "choices": [
                                {
                                    "text": "Leave the elves to their devices",
                                    "outcome": "Encounter ends.",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "We aren't interested in helping elves!",
                    "outcome": "\"Hmph fine then I suppose, go on about your day then.\"",
                    "choices": [
                        {
                            "text": "Leave the elves to their devices",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
