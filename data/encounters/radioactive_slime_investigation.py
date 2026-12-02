# Radioactive Slime Investigation (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Radioactive_Slime_Investigation)

encounter = {
    "name": "Radioactive Slime Investigation",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Radioactive_Slime_Investigation",
    "description": "Through the twisting tunnels of the sewer, you spot a green glow emanating further in.",
    "choices": [
        {
            "text": "Cautiously go towards the light.",
            "outcome": "After a bit of walking, you reach the source of the light. A large glowing slime stands in your way. It's emanating some sort of strange energy...",
            "choices": [
                {
                    "text": "Attack!",
                    "outcome": "Initiate Combat: Radioactive Slime.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Go another way.",
            "outcome": "Encounter ends.",
            "choices": [],
        },
    ],
}
