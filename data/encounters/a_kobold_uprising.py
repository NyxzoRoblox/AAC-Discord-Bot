# A Kobold Uprising (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/A_Kobold_Uprising)

encounter = {
    "name": "A Kobold Uprising",
    "url": "https://anaveragecampaign.miraheze.org/wiki/A_Kobold_Uprising",
    "description": "Walking through the mines you hear a chanting coming from ahead, the voices of what appear to be Kobold workers echo through the halls. What will you do?",
    "choices": [
        {
            "text": "Pay the group no mind.",
            "outcome": "You walk away and leave the encounter",
            "choices": [],
        },
        {
            "text": "Approach the group",
            "outcome": "\"What do we want!\" the ring leader spouts \"More breaks!\" the crowd replies \"When do we want em!\" the leader spouts once more \"Now!\" They reply once more.",
            "choices": [
                {
                    "text": "Whats going on?",
                    "outcome": "The Kobolds quickly turn their attention to you. \"We're protesting unfair working conditions in these mines!\" one Kobold says with a childlike enthusiasm. \"And we wanna unionize!\" Another adds.",
                    "choices": [
                        {
                            "text": "What if instead you got back to work?",
                            "outcome": "As you ask your ill timed question the room goes silent. Each Kobold looks at you with a look of disbelief, they know not how one could be so out of touch. And within an instant, they charge.",
                            "choices": [
                                {
                                    "text": "Face the workers.",
                                    "outcome": "Initiate combat: 3 Kobold Worker",
                                    "choices": [],
                                },
                            ],
                        },
                        {
                            "text": "Im with you guys!",
                            "outcome": "Right as you pledge your allegiance to the Kobold cause, a Dwarven Overseer comes with an entourage of blasters. \"Whats all this racket in here! There will be NO unions, NO breaks, AND MOST OF ALL NO TIME WITH YOUR FAMILIES!!!!\" The dwarf shouts as the Kobolds look in his direction for a moment and charge.",
                            "choices": [
                                {
                                    "text": "Face the workers.",
                                    "outcome": "Battle the kobolds",
                                    "choices": [],
                                },
                                {
                                    "text": "Face the Dwarves",
                                    "outcome": "Battle the dwarves Unlocks the underdog boon if victorious",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
                {
                    "text": "GET BACK TO WORK!",
                    "outcome": "You shout out your commands to no avail. The Kobolds instead turn their pickaxes to you, charging in an instant \"NEVER!!!!!\" They scream out as a form of battle cry. Initiate combat: 3 Kobold Worker",
                    "choices": [],
                },
            ],
        },
    ],
}
