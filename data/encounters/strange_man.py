# Strange Man (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Strange_Man)

encounter = {
    "name": "Strange Man",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Strange_Man",
    "description": "A hooded figure stands just beyond a tree, he seems to be watching you from afar. What will you do?",
    "choices": [
        {
            "text": "Mind your business and leave.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the strange man.",
            "outcome": "\"Hey... Been watching you for a while now.. Surprised you saw me though, you've got potential... Want to learn the way of the hidden blade?\"",
            "choices": [
                {
                    "text": "Become one of the blades",
                    "outcome": "Unlocks the Assassin subclass (Requires Rogue).",
                    "choices": [],
                },
                {
                    "text": "Reject the offer, but take notes of his techniques",
                    "outcome": "The encounter ends. Gain +3% Crit Chance for the entire run.",
                    "choices": [],
                },
            ],
        },
        {
            "text": "Strike before he can.",
            "outcome": "\"You really want to fight me? If that's what you want..\" The man, smilling, brandishes a dagger cloaked in shadow.",
            "choices": [
                {
                    "text": "Attack the assassin.",
                    "outcome": "Initiate Combat: Assassin.",
                    "choices": [],
                },
            ],
        },
    ],
}
