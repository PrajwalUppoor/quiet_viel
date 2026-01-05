# script.rpy - Main entry point

# Define Characters
define rohan = Character("Rohan", color="#4db6ac", image="rohan") # You / Nerdo - Emotional Anchor, Intuitive
define kiran = Character("Kiran", color="#e57373", image="kiran") # Weirdo - Jealous, Impulsive
define dev = Character("Dev", color="#90a4ae", image="dev") # Jerdo - Cold, Distant
define aarohi = Character("Aarohi", color="#ba68c8", image="aarohi") # Heroine - Vulnerable, Central Figure
define meera = Character("Meera", color="#ffb74d", image="meera") # Best Friend - Confidante
define anagha = Character("Anagha", color="#ff8a65", image="anagha") # Twin 1 - Soft, Nurturing
define anusha = Character("Anusha", color="#ff8a65", image="anusha") # Twin 2 - Bold, Cheeky
define riyaz = Character("Riyaz", color="#546e7a", image="riyaz") # The Senior/Villain
define unknown = Character("???", color="#9e9e9e")

# Define Variables
default mental_health = 50
default trust_score = 0
default awareness = 0
default romance_points = 0
default kiran_suspicion = 0

# Music & Backgrounds placeholders (Names only, assets not provided)
# image bg bangalore_street = "bg_bangalore.jpg"
# image bg cafe = "bg_cafe.jpg"
# image bg hospital = "bg_hospital.jpg"

label start:
    # Disclaimer
    scene black
    centered "{b}Disclaimer:{/b}\nThis game deals with heavy themes including emotional manipulation, religious coercion, mental health struggles, and abuse.\nIt is based on real events intended to raise awareness.\nViewer discretion is advised."
    pause 3.0

    # Intro
    centered "Padmanabhnagar, Bangalore.\nA peaceful place where stories hide behind quiet veils."

    jump chapter1_meeting

label end_game:
    centered "Thank you for playing."
    return
