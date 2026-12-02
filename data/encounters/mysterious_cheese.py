# Mysterious Cheese (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Mysterious_Cheese)

encounter = {
    "name": "Mysterious Cheese",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Mysterious_Cheese",
    "description": "You spot a strange piece of cheese sitting on the ground. It looks oddly suspicious",
    "choices": [
        {
            "text": "Approach the suspicious cheese",
            "outcome": "As you approach, you hear a few squeaks from above. You look up, and there are 4 humanoid looking rats raining down on you! They don't seem friendly!",
            "choices": [
                {
                    "text": "Reorganize yourself and prepare to fight.",
                    "outcome": "Initiate Combat: Kowalski, Skipper, Rico, and Private",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Turn back.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
    ],
}
