# The Prisoner (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/The_Prisoner)

encounter = {
    "name": "The Prisoner",
    "url": "https://anaveragecampaign.miraheze.org/wiki/The_Prisoner",
    "description": "You end up in a strangely desolate part of the dungeon. The walls are lined with prison cells, yet one sticks out to you. What will you do?",
    "choices": [
        {
            "text": "Take a better look at the cell",
            "outcome": "\"Hey there!\" A voice from within the cell says, excited to make itself known. \"Have you come to finally let me free? I've waited long enough, haven't I?\"",
            "choices": [
                {
                    "text": "How long have you been here?",
                    "outcome": "\"Far too long, my boy... You must release me...\"",
                    "choices": [
                        {
                            "text": "Leave the creature to his eternal prison",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                        {
                            "text": "Pick the lock to the cell (Rogue)",
                            "outcome": "As the cell creaks open, the figure within slithers it's way out. You have released something you shouldn't have. A forgotten horror lost to the dungeon until YOU released it. The time is now, end this.",
                            "choices": [
                                {
                                    "text": "Face the prisoner",
                                    "outcome": "Initiate Combat: Mr Bones",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Open the cell (Requires: Mysterious Key)",
                            "outcome": "As the cell creaks open, the figure within slithers it's way out. You have released something you shouldn't have. A forgotten horror lost to the dungeon until YOU released it. The time is now, end this.",
                            "choices": [
                                {
                                    "text": "Face the prisoner",
                                    "outcome": "Initiate Combat: Mr Bones",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "Pick the lock to the cell (Rogue)",
                    "outcome": "As the cell creaks open, the figure within slithers it's way out. You have released something you shouldn't have. A forgotten horror lost to the dungeon until YOU released it. The time is now, end this.",
                    "choices": [
                        {
                            "text": "Face the prisoner",
                            "outcome": "Initiate Combat: Mr Bones",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Open the cell (Requires: Mysterious Key)",
                    "outcome": "As the cell creaks open, the figure within slithers it's way out. You have released something you shouldn't have. A forgotten horror lost to the dungeon until YOU released it. The time is now, end this.",
                    "choices": [
                        {
                            "text": "Face the prisoner",
                            "outcome": "Initiate Combat: Mr Bones",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Nope, we'll be leaving",
                    "outcome": "\"Hmph... I'll be free one day, no matter what,\" the prisoner says with a chuckle. Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Quickly exit this area",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
