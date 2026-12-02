# A Strange Aura (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Strange_Aura)

encounter = {
    "name": "A Strange Aura",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Strange_Aura",
    "description": "As you step into the room, a strange red glow begins to descend. The strange light feels familiar, but wrong. It commands you to permit the arrival of something not from this world.",
    "choices": [
        {
            "text": "Allow what will be to be",
            "outcome": "An orb slowly lowers itself from overhead. \"Bitterness, Happiness, Evil, Good, Darkness, Light. All will bear witness to the birth of a new chaos.\"",
            "choices": [
                {
                    "text": "Prepare for the ensuing battle",
                    "outcome": "As you prepare yourselves, the orb begins to break into small pieces as something crawls out from within. Its appearance heralds the end. Everything is on the line.",
                    "choices": [
                        {
                            "text": "Face the end",
                            "outcome": "Initiate Combat: Baby",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
