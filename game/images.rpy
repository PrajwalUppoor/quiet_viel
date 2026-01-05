init -1:
    # ----------------------
    # TRANSFORMS
    # ----------------------
    transform left_pos:
        xalign 0.15
        yalign 1.0

    transform right_pos:
        xalign 0.85
        yalign 1.0

    transform far_right:
        xalign 0.95
        yalign 1.0

    transform center_pos:
        xalign 0.5
        yalign 1.0

    # ----------------------
    # BACKGROUNDS (Resized to 2560x1706)
    # ----------------------
    image bg bangalore_street = im.Scale("images/backgrounds/road_night.png", 2560, 1706)
    image bg cafe = im.Scale("images/backgrounds/cafe.png", 2560, 1706)
    image bg room = im.Scale("images/backgrounds/room.png", 2560, 1706)
    image bg bedroom_night = im.Scale("images/backgrounds/room.png", 2560, 1706)
    image bg restaurant = im.Scale("images/backgrounds/restaurant.png", 2560, 1706)
    image bg office_building = im.Scale("images/backgrounds/mall.png", 2560, 1706)
    image bg street_evening = im.Scale("images/backgrounds/road_night.png", 2560, 1706)
    image bg street_night = im.Scale("images/backgrounds/road_night.png", 2560, 1706)
    image bg dark_room = im.Scale("images/backgrounds/dark.png", 2560, 1706)
    image bg living_room = im.Scale("images/backgrounds/home.png", 2560, 1706)
    image bg white = Solid("#ffffff")
    image bg black = Solid("#000000")

    # ----------------------
    # CHARACTERS (Resized to 700x1050)
    # ----------------------
    
    # Rohan (Nerdo / You)
    image rohan = im.Scale("images/characters/rohan/rohan_normal.png", 700, 1050)
    image rohan happy = im.Scale("images/characters/rohan/rohan_happy.png", 700, 1050)
    image rohan sad = im.Scale("images/characters/rohan/rohan_sad.png", 700, 1050)
    
    # Kiran (Weirdo)
    image kiran = im.Scale("images/characters/kiran/kiran_normal.png", 700, 1050)
    image kiran angry = im.Scale("images/characters/kiran/kiran_angry.png", 700, 1050)
    image kiran jealous = im.Scale("images/characters/kiran/kiran_jealous.png", 700, 1050)
    
    # Aarohi (Heroine)
    image aarohi = im.Scale("images/characters/aarohi/aarohi_normal.png", 700, 1050)
    image aarohi happy = im.Scale("images/characters/aarohi/aarohi_happy.png", 700, 1050)
    image aarohi crying = im.Scale("images/characters/aarohi/aarohi_crying.png", 700, 1050)
    image aarohi sad = im.Scale("images/characters/aarohi/aarohi_sad.png", 700, 1050)
    
    # Dev (Jerdo / Ishan sprite)
    image dev = im.Scale("images/characters/ishan/ishan_cold.png", 700, 1050)
    
    # Riyaz (Senior / Arjun sprite)
    image riyaz = im.Scale("images/characters/arjun/arjun_fakesmile.png", 700, 1050)
    
    # Twins (Anagha / Anusha)
    image anagha = im.Scale("images/characters/anya_riya/anya_riya.png", 700, 1050)
    image anusha = im.Scale("images/characters/anya_riya/anya_riya_2.png", 700, 1050)

    # Meera (Using a placeholder or re-using a sprite)
    image meera = im.Scale("images/characters/anya/anya_calm.png", 700, 1050) # Fallback if specific file missing, check dir later

