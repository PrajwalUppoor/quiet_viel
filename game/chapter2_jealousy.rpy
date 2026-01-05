label chapter2_jealousy:
    play music "audio/music/awkward.wav" fadein 2.0
    scene bg bangalore_street
    
    "Days turned into weeks. We became inseparable. But shadows grow longer when the sun is bright."
    
    show rohan at left_pos
    show kiran at right_pos
    
    kiran "She likes me, bro. I can feel it."
    
    rohan "Kiran, she sees us as friends. Don't push it."
    
    "He didn't listen. He used a friend's phone to text her, giving hints. She figured it out immediately. It was his style. Desperate."
    
    scene bg room
    
    "She called me that night."
    
    aarohi "Rohan, tell him to stop. I don't see him that way. Please make him understand."
    
    "I told him. Softly. But rejection, for a guy like Kiran, is an insult."
    
    kiran "You're trying to keep her for yourself, aren't you?"
    
    rohan "It's not like that. She trusts me."
    
    "He backed off, but his eyes changed. Coldness replaced the friendship. He started dating a classmate, but he was still obsessed with Aarohi."
    
    "He started whispering things to her. Poisoning the well. Suddenly, she stopped talking to me."
    
    scene bg bedroom_night
    "I had a dream. I have these... intuitions. I saw her in a dark web, being drained. I knew he was manipulating her."
    
    "I asked the twins - Anagha and Anusha - to help me reach her. We set up a meeting."
    
    jump restaurant_scene

label restaurant_scene:
    scene bg restaurant with fade
    "She agreed to see me. But she picked a table near the smoking area. She knows I hate smoke. It makes me cough. She did it on purpose."
    
    show aarohi at center_pos
    
    "She sat there, silent. The air was thick with unsaid accusations."
    
    rohan "Aarohi..."
    
    "Silence."
    
    rohan "Okay. Let's play a game."
    
    aarohi "What game?"
    
    rohan "Staring contest. Look into my eyes. Don't blink."
    
    "I didn't care about the people watching. My intentions were pure. I just wanted my friend back."
    
    "She looked at me. Angry at first. Then... confusion. Then..."
    
    aarohi "Pfft..."
    
    "She burst out laughing. The ice shattered."
    
    aarohi "Why did you do this to me? Why did you say those things?"
    
    rohan "I didn't. Kiran told you that, didn't he?"
    
    "I told her everything. How he isolated us. How he used my silence against me."
    
    aarohi "I... I warned you not to tell anyone. If you tell others, he will twist it again."

    rohan "I won't. But you need to know who your friends are."
    
    "We spent the rest of the day shopping, eating ice cream. I went to her house. I helped her with small things. I played Truth or Dare with her - not for fun, but to heal her."
    
    menu:
        "Give her a healing task":
            call healing_task
        "Just talk":
            pass

    jump chapter3_descent

label healing_task:
    rohan "Truth or Dare."
    aarohi "Dare."
    rohan "I dare you to hug your step-sister today. Just once."
    aarohi "Rohan, I..."
    rohan "Trust me. Be the bigger person."
    
    "She did it. Slowly, I made her change her step-mother's contact name from 'Unknown' to 'Mother'. Small steps to fix a broken heart."
    return
