# Intimidating Divinity (from the AAC Wiki: https://anaveragecampaign.miraheze.org/wiki/Intimidating_Divinity)

encounter = {
    "name": "Intimidating Divinity",
    "url": "https://anaveragecampaign.miraheze.org/wiki/Intimidating_Divinity",
    "description": "Sitting alone in the mines polishing his blade you spot a paladin of the empire. He seems far from home, but despite that truth, you feel an intimidating confidence radiating from within his very soul.",
    "choices": [
        {
            "text": "Leave in silence.",
            "outcome": "You walk away and leave the encounter.",
            "choices": [],
        },
        {
            "text": "Approach the man.",
            "outcome": "The man looks up at you and nods in acknowledgement. \"Well met, I take it you're travelers much the same as I.\" The man relaxes a bit. \"I suppose we are comrades in arms in that way then. Stay a while and rest if need be. Or continue on your journey, I mind not either way\"",
            "choices": [
                {
                    "text": "Who are you?",
                    "outcome": "The man straightens his posture as he speaks.\"I am Grandmaster Knight Peranil, a decorated agent of the empire.\" he states with pride. \"I am one grateful to be blessed by Vaalv. He who bestows light to his champions.\" As he continues an odd glow almost envelopes him.",
                    "choices": [
                        {
                            "text": "Vaalv? Tell me more.",
                            "outcome": "The man tilts an eyebrow up.\"Vaalv, the mote of light and the one who guides my blade.\" The man smirks as he speaks, a sense of warmth fills the area as if some greater force is wrapping itself around you like a fuzzy blanket. \"He is one of the deities worshipped within the Empire, and the one who I dedicate my life and service to\" the paladin spares no time explaining, he seems eager to share.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Why are you here?",
                    "outcome": "The man appears to mull over the question for a moment. \"Im here to investigate the underking. But more than that im here to build an understanding of this sect of Dwarven civilization, for better or worse my duty will guide the Empire's hand.\" The man says with a stern tone. \"There is much to be done, foes to be felled, and darkness to quell. And as his champion I must quell it\" The man speaks as if reciting a mantra.",
                    "choices": [
                        {
                            "text": "Who is he?",
                            "outcome": "The man tilts an eyebrow up.\"Vaalv, the mote of light and the one who guides my blade.\" The man smirks as he speaks, a sense of warmth fills the area as if some greater force is wrapping itself around you like a fuzzy blanket. \"He is one of the deities worshipped within the Empire, and the one who I dedicate my life and service to.\" the paladin spares no time explaining, he seems eager to share.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Rest alongside the paladin.",
                    "outcome": "As you sit down to rest alongside the paladin minutes turn to hours. You chat about your adventures, your hopes, and your dreams. As you both stand up to leave, you feel that you've found a new friend. You shake hands and move on. 40% MaxHP Healing Cleanses 1 Exhaustion",
                    "choices": [
                        {
                            "text": "Continue your journey.",
                            "outcome": "Encounter ends.",
                            "choices": [],
                        },
                    ],
                },
                {
                    "text": "Assault the paladin",
                    "outcome": "As you draw your weapons and ready yourselves the paladin calmly takes his stance. For a moment he is silent \"You forsake my kindness then. ?\" He seems genuinely puzzled for a moment. \"Very well then\".",
                    "choices": [
                        {
                            "text": "...",
                            "outcome": "In an instant the paladin's demeanor shifts, the once calm and collected man is now staring at you with a light in his eyes that pierces the soul \"I shall see you slain on my honour as Grandmaster Knight Peranil.\" He prepares himself with a shrug. \"Let us commence.\"",
                            "choices": [
                                {
                                    "text": "Face the paladin.",
                                    "outcome": "Initiate Combat: Grandmaster Knight Peranil",
                                    "choices": [],
                                },
                            ],
                        },
                    ],
                },
            ],
        },
    ],
}
