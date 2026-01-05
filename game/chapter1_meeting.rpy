label chapter1_meeting:
    play music "audio/music/warm_theme.wav" fadein 2.0
    scene bg bangalore_street with fade

    "Bangalore evenings have a way of feeling eager. Like something is about to happen."

    rohan "We were just admins of 'Padmanabhnagar Memes'. Just names on a screen. Jerdo, Nerdo, Weirdo."
    rohan "I was Nerdo - Rohan. Trying to stay hidden, posting stories from different places to throw them off."
    
    show kiran at left_pos
    show dev at right_pos
    
    kiran "Dude, we have to find her. The new admin. She's here somewhere."
    
    dev "Relax, Weirdo. It's just a meetup. Don't be desperate."

    rohan "That was Kiran (Weirdo) and Dev (Jerdo). My gang."
    
    "We finally met her near SLV Hotel. A common hangout."
    
    show aarohi at center_pos with dissolve
    
    "There she was. Aarohi."
    
    aarohi "So... you guys couldn't catch me?"
    
    kiran "We were close! I knew it was you."

    "Kiran was already staring. He always had that look. The look of someone who wants what he sees, immediately."

    scene bg cafe with fade
    "Modalamane Cafe. Fancy, veg, good ambience. The perfect place for masks to come off."

    show aarohi at center_pos
    show rohan at left_pos
    show kiran at right_pos

    "She sang for us. A classical song. Her voice had pain in it, ancient and deep."

    play music "audio/music/sad_piano.wav" fadeout 1.0 fadein 2.0

    aarohi "It's... nice to have friends. Real friends."
    
    rohan "You okay?"
    
    aarohi "Not really. My mom... I lost her when I was a kid."
    aarohi "My dad married again. I couldn't accept her. Step-mother. Step-sister."
    aarohi "My own sister married a guy she met on a flight and moved to the US. She only visits once every two years."
    
    "Tears rolled down her cheeks. It wasn't just a story; it was a confession of loneliness."
    
    aarohi "I feel... alone in that house. Like a stranger."
    
    kiran "You're not alone anymore. We're here."
    
    rohan "He's right. We're family now. Whatever you need, we got you."

    "We meant it. All of us. Tears fell from our eyes too. In that moment, we were a shield around her."
    
    $ mental_health += 5
    $ trust_score += 10
    
    jump chapter2_jealousy
