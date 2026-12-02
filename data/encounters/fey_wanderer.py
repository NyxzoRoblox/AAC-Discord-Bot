# Fey Wanderer (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Fey_Wanderer(Encounter))

encounter = {
    "name": "Fey Wanderer",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Fey_Wanderer(Encounter)",
    "description": "You spot an odd man resting against a tree in a majestic section of the forest. what will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "”Hail! Have you come to explore this wonderous part of the forest too?\" The man says with a charming wonder filled voice. \"I seek out areas like this wherever I go, I can teach you my ways if you wish to learn!\"",
            "choices": [
                {
                    "text": "Pay attention to his teachings",
                    "outcome": "Unlocks the Fey Wanderer subclass (Requires Ranger).",
                    "choices": [],
                },
                {
                    "text": "Scavenge around the magical forest",
                    "outcome": "The encounter ends. You get 1-3x of Pixie Dust, Fluorescent Flower, and Red Flower each.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Assault the man.",
            "outcome": "\"Hmm so you seek to bring hate to this forest? I'll slay you before that ever comes to pass..\" The man says, clutching his bow tight.",
            "choices": [
                {
                    "text": "Attack the wanderer",
                    "outcome": "Initiate Combat: Feyling.",
                    "choices": [],
                },
            ],
        },
    ],
}
