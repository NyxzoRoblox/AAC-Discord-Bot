# An Ominous Cliff (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/An_Ominous_Cliff)

encounter = {
    "name": "An Ominous Cliff",
    "url": "https://anaveragecampaign.miraheze.org/wiki/An_Ominous_Cliff",
    "description": "You spot a man stationed alone in a desolate portion of the dungeon, peering into the void. what will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "\"Oh... An adventurer? have you come to learn the way of whispers? Or simply, peer into the void alongside me... \" The man seems more than content simply peering into nothingness, but all the same interested in your goals.",
            "choices": [
                {
                    "text": "Become a Bard of Whispers",
                    "outcome": "Unlocks the Bard of Whispers subclass (Requires Bard). \"The void creeps in whenever it can... It always with it escapees. He seems as if for a moment he's deep in thought. \"What could be below that causes this behavior in them? Or are they merely destined to creep into our world?\"",
                    "choices": [
                        {
                            "text": "I think it's just their nature",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                        {
                            "text": "There must be something terrifying in there...",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Reject the offer, but peer off into the void with him.",
                    "outcome": "Gain 1.5% Dodge Chance \"The void creeps in whenever it can... It always with it escapees. He seems as if for a moment he's deep in thought. \"What could be below that causes this behavior in them? Or are they merely destined to creep into our world?\"",
                    "choices": [
                        {
                            "text": "I think it's just their nature",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                        {
                            "text": "There must be something terrifying in there...",
                            "outcome": "Encounter ends",
                            "choices": [],
                        },
                    ],
                },
            ],
        },
        {
            "text": "Attack him from behind.",
            "outcome": "Initiate Combat: Altrix and two Strange Phantom.",
            "choices": [],
        },
    ],
}
