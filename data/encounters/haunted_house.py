# Haunted House (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Haunted_House)

encounter = {
    "name": "Haunted House",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Haunted_House",
    "description": "Walking the streets you spy a house adorned in cobwebs and spooky vibes. Outside, small children cower.",
    "choices": [
        {
            "text": "Approach the home",
            "outcome": "\"P-Please don't go in there! I-It's, HAUNTED!!!!.\" A child says, trying their best to stay away from the home.",
            "choices": [
                {
                    "text": "Let me take a look",
                    "outcome": "With a few more pleading cries the children relent as you walk into the supposedly haunted house... For a moment, things are quiet, it seems the house is empty...",
                    "choices": [
                        {
                            "text": "Investigate more of the house",
                            "outcome": "As you move deeper into the house, the walls begin to creak and groan, as the building begins to illuminate with ghostly light! In an instant, ethereal beings from beyond descend upon you. \"Boooo we will haunt youuuuuu\"",
                            "choices": [
                                {
                                    "text": "Face the ghosts",
                                    "outcome": "Initiate Combat: Halloween Spirit, Giant Halloween Spirit, Halloween Spirit",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Go another way",
            "outcome": "The encounter ends.",
            "choices": [],
        },
    ],
}
