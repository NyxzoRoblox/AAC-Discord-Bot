# Overgrown Room (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Overgrown_Room)

encounter = {
    "name": "Overgrown Room",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Overgrown_Room",
    "description": "You stumble across a room filled with strange plant life. Vines, bushes, and trees have overtaken this room. Some odd flowers stick out from the bushes nearby. What will you do?",
    "choices": [
        {
            "text": "Inspect the strange flowers",
            "outcome": "The strange flowers seem to shift slightly as you approach. Their glow illuminates you and the room around you. You feel the urge to take them with you, though, they're lined with sharp thorns.",
            "choices": [
                {
                    "text": "Take some flowers",
                    "outcome": "You feel the flowers' gratitude as you pluck them from the bush and place them in your backpack. -10 HP Unlock the Prickly Thorns Achievement (Thornmail Boon) Encounter ends.",
                    "choices": [],
                },
                {
                    "text": "Walk away from the strange plant life",
                    "outcome": "You feel the energy of the room begin to shift as if the flowers felt disrespected by your refusal to pluck them. Encounter ends.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Move on from the scene",
            "outcome": "You exit the scene without issue. Encounter ends.",
            "choices": [],
        },
    ],
}
