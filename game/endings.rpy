label ending_choice:
    scene bg white
    
    "The fog in her eyes began to lift. She looked at Riyaz, then at us."
    
    "Her mental health, her trust in us... it all came down to this moment."
    
    if mental_health > 60 and awareness > 5:
        jump ending_healing
    else:
        jump ending_ambiguous

label ending_tragic:
    scene bg black
    
    "We lost her."
    
    "She married him. She moved away. We never saw her again."
    
    "Sometimes I see her profile picture change. A shadow in a veil. A stranger."
    
    "We failed because we let our own egos, jealousies (Kiran), and coldness (Dev) get in the way of saving a friend."
    
    "We weren't there when it mattered most."
    
    centered "{b}BAD ENDING: THE QUIET VEIL{/b}"
    return

label ending_ambiguous:
    scene bg street_evening
    
    "She left him... but she didn't come back to us."
    
    "The damage was done. She moved to another city. Alone."
    
    "She survived. But she lost her sparkle. The manipulation left deep scars."
    
    "At least she is free. But at what cost?"
    
    centered "{b}NEUTRAL ENDING: SCARS{/b}"
    return

label ending_healing:
    scene bg cafe
    
    "It took time. Therapy. Support. But she came back."
    
    show aarohi happy at center
    
    "We were at Modalamane Cafe again."
    
    aarohi "I missed this. I missed... me."
    
    rohan "We missed you too."
    
    "She started singing again. Not a sad song this time. A song of freedom."
    
    "We learned our lesson. We learned that 'small things' - a text, a jealousy, a silence - can ruin a life. But 'small things' - a hug, a truth, a persistent friend - can also save one."
    
    "We became the family she needed. And in saving her, we saved ourselves."
    
    centered "{b}GOOD ENDING: A PERFECT HARMONY{/b}"
    
    "This game is dedicated to all those who have suffered in silence. You are not alone. Awareness is the first step to freedom."
    return
