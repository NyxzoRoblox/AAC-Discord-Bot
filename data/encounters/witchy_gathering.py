# Witchy Gathering (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Witchy_Gathering)

encounter = {
    "name": "Witchy Gathering",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Witchy_Gathering",
    "description": "You spot a gaggle of witches from afar, they appear to be brewing something within a large cauldron. One of them beckons you toward the suspicious concoction. What do you do?",
    "choices": [
        {
            "text": "Approach the cauldron",
            "outcome": "As you step toward the cauldron, leaning over it you notice the bubbling brew smells a both sweet and sour, as the aromas alternate through your senses. The old witch urges you to take a sip. You feel yourself drawn to the brew, somehow the odd smell is alluring...",
            "choices": [
                {
                    "text": "Take a sip (random effect)",
                    "outcome": "As you sip from the brew, something begins to churn within you as the taste hits you in an instant, sweet and sour at the same time... spookily so indeed... Effect: Random effect",
                    "choices": [
                        {
                            "text": "Okay?",
                            "outcome": "The encounter ends.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Actually, I'm good",
                    "outcome": "You deny the coven's offer. They cackle wildly and resume their chanting as you flee from the cauldron.",
                    "choices": [
                        {
                            "text": "Continue on your journey",
                            "outcome": "The encounter ends.",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Deny the offer",
            "outcome": "You deny the coven's offer. They cackle wildly and resume their chanting as you flee from the cauldron.",
            "choices": [
                {
                    "text": "Continue on your journey",
                    "outcome": "The encounter ends.",
                    "choices": [],
                },
            ],
        },
    ],
}
