# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

#image bg void = Movie(play="images/backgrounds/animated/the_void.webm", loop=True)

# The game starts here.

label start:
    call init_quests
    #jump ch1_intro

    play music "zen.ogg" fadeout 2.0 fadein 2.0
    scene knewton
    scene bg_sun_animated
    with Fade(1.0, 0.5, 2.0)
    show sun_particles
    

    #wait 1 seconds
    pause 0.5
    """
    Who.... am I?

    What... am I doing here? Why am I here in the first place?
    """
    pause 1.0
    """
    Hmm... I feel like I've been here before.

    For a long time...
    """
    pause 0.5
    "a... very long time..."
    pause 1.0
    "I... I feel like I have a purpose here."
   
    menu:
        "For the longest time, I've always had a feeling that I would become a..."

        "world-renowned scientist":
            $ likes_science = True
            "...so I could save lives and make the world a better place."
            $ notify_event("Your character has a passion for science!", icon="images/ui/icons/science_icon.png")
           
        "generational artist":
            $ likes_art = True
            "...one artwork could sell for millions!"
            $ notify_event("Your character has a passion for art!", icon="images/ui/icons/art_icon.png")
            
        "professional gamer":
            $ likes_games = True
            "...If I make it big, I can just stay home and play games all day!"
            $ notify_event("Your character has a passion for gaming!", icon="images/ui/icons/gaming_icon.png")

        "world-class athlete":
            $ likes_sports = True
            "...I always wanted to share a stage with the best athletes in the world!"
            $ notify_event("Your character has a passion for sports!", icon="images/ui/icons/sports_icon.png")

        "famous influencer":
            $ likes_influencing = True
            "...millions of people would know my name!"
            $ notify_event("Your character has a passion for being an influencer!", icon="images/ui/icons/influencer_icon.png")


    "Ah, I'm getting lost in my own world, again. I should probably focus on the task at hand."
   

    "???" "Wake up, {b}[player_name()]{/b}! It's your first day at Knewton Academy! You should probably get up and get ready for your first class!"

    "{b}[player_name()]{/b}" "Wait... my name is {b}[player_name()]{/b}?!"

    "That dream again... The same sun. The same voice in my head, asking the same question."

    "One of these days, I'm going to stay asleep long enough to hear the answer."

    #jump to intro chapter
    jump ch1_intro

  
    return
