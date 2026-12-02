# Kobold Inventor (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Kobold_Inventor)

encounter = {
    "name": "Kobold Inventor",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Kobold_Inventor",
    "description": "You find a kobold hard at work. He seems to be crafting a new weapon of some sort. what will you do?",
    "choices": [
        {
            "text": "Leave him be.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the kobold.",
            "outcome": "As you approach the kobold he jerks backward in fright before letting out a sigh of relief. \"Oh, I thought you were someone else...\" The kobold says shakily. Perhaps you are interested what I'm doing?\" He says eager for a potential assistant.",
            "choices": [
                {
                    "text": "Reject the offer.",
                    "outcome": "Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Ready your weapons against the kobold.",
                    "outcome": "Initiate Combat: Kobold Artificer",
                    "choices": [],
                },
                {
                    "text": "Yep I came to work.",
                    "outcome": "\"Excellent! I've learnt the ways of an artificer through stolen dwarven manuscripts. Oh but don't worry, I am willing to share some of my knowledge!\" The kobold says snarkily. \"Lets get started then\".",
                    "choices": [
                        {
                            "text": "Try to understand the manuscripts by yourself",
                            "outcome": "Gain: 1 Stat Point 1% Energy Gain",
                            "choices": [],
                        },
                        {
                            "text": "Learn under the tutelage of the kobold",
                            "outcome": "Unlocks the Artificer subclass (Requires Mage).",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
    ],
}
