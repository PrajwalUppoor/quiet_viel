label chapter4_climax:
    play music "audio/music/void.wav" fadein 2.0
    scene bg dark_room
    
    "The isolation was complete. Aarohi was a ghost in her own life."
    
    show rohan at left_pos
    
    rohan "We were running out of time. My intuition was screaming. She was in danger."
    
    "I gathered the gang. The ones who still cared. Anagha, Anusha (The Twins), even Meera."
    
    show anagha at center_pos
    show anusha at far_right
    
    anagha "We can't just leave her, Rohan. Who cares if she blocked us?"
    
    anusha "Yeah, let's storm the place if we have to!"
    
    rohan "No. We need to be smart. Riyaz is manipulative. If we push too hard, he'll convince her we're the villains."
    
    "We had two choices. A direct confrontation, or a subtle rescue mission involving her family."
    
    menu:
        "Direct Confrontation (Risky)":
            $ trust_score -= 5
            $ awareness += 2
            jump path_confrontation
            
        "Contact her Parents & Organize Intervention (Smart)":
            $ mental_health += 10
            $ awareness += 10
            jump path_intervention

label path_confrontation:
    scene bg street_night
    
    "We went to their apartment. Me and Weirdo (who insisted on coming)."
    
    show kiran at right_pos
    
    "Kiran started shouting. Banging on the door."
    
    kiran "Come out! We know what you're doing to her!"
    
    "It was a disaster. Riyaz opened the door, calm as a cucumber."
    
    show riyaz at center_pos
    
    riyaz "See, Aarohi? They come here to harass us. They are crazy."
    
    "Aarohi looked at us with fear. not at him, but at us. We just confirmed his narrative."
    
    jump ending_tragic

label path_intervention:
    scene bg living_room
    
    "We contacted her step-mother. Her sister in the US. We showed them the proof. The changes. The brainwashing."
    
    "They flew down. We staged an intervention."
    
    show aarohi at center_pos
    
    "It wasn't angry. It was filled with love. We reminded her of who she was."
    
    rohan "Aarohi, remember the song you sang at the cafe? Remember the taste of the food you loved? That's you. Not this person who lives in fear."
    
    "We didn't attack her faith. We attacked the fear."
    
    jump ending_choice
