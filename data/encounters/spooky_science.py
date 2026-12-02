# Spooky Science (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Spooky_Science)

encounter = {
    "name": "Spooky Science",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Spooky_Science",
    "description": "As you approach the scene of what appears to be a science experiment gone wrong, you notice puddles of pink goo scattered across the scene. Perhaps they hold a clue to what happened here.",
    "choices": [
        {
            "text": "Follow the goo",
            "outcome": "The sludge seems to trail into an open shelter just ahead. It's hard to tell, but it looks like it might lead you down into a basement of some sorts.",
            "choices": [
                {
                    "text": "Press Onwards",
                    "outcome": "Ooze and bile, rotting men and dark deeds make themselves known as the result of whatever experiment occured here rears its despicable head... In an instant, the ghoulish creations seem to be lumbering toward YOU! You must act fast... Lest you become Halloween dinner...",
                    "choices": [
                        {
                            "text": "Attack!",
                            "outcome": "Initiate Combat: Spooky Slime, Experiment Gone Wrong",
                            "choices": [],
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
