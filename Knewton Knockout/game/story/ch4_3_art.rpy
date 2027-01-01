# game/story/ch4_3_art.rpy
# Teacher: Ms. Rivera (warm, sees the good in everything)
# Classmates: Sam (laid-back doodler with a lucky beanie), and Allenna from chapter 3
# Stat: creativity

default Sam_friendship = 0.2

label ch4_3_art:

    scene arts room day
    with fade

    "{b}Third class: Art{/b}"
    "The room smells like paint. Someone has already drawn a tiny frog on your easel."

    show sam default at full_body(0.25) with dissolve

    sam default "That's Gerald. He comes with the seat."
    sam happy "I'm Sam. I draw on things. Mostly things I'm not supposed to draw on."

    menu ch4_sam_choice:
        "What do you say to Sam?"

        "\"Nice to meet you, Sam. You too, Gerald.\"":
            $ Sam_friendship += 0.1
            $ notify_event("Sam and Gerald like you.", icon="images/ui/icons/relationship_positive.png")
            sam happy "He says hi back. He's shy."

        "\"Isn't it a bit warm for a beanie?\"":
            sam default "It's a lucky beanie. I wore it the day I found a sandwich."
            sam default "A wrapped one. I'm not an animal."

        "Wipe Gerald off the easel":
            $ Sam_friendship -= 0.1
            $ notify_event("Sam will miss Gerald.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            sam sad "He was three minutes old."

    show allenna happy at char_spot(0.75, scale=1.5) with dissolve

    if Allenna_friendship >= 0.25:
        allenna happy "You're in my art class! I saved you the good brushes!"
    else:
        allenna think "Oh, it's you. Well, the brushes are over there."

    hide sam
    hide allenna
    show rivera happy at full_body
    with dissolve

    rivera happy "Hello, my wonderful artists! I'm Ms. Rivera. In this room, there are no mistakes, only surprises."

    if likes_art:
        "Your fingers are already itching to pick up a brush. This is what you've been waiting for all day."

    rivera default "Let's warm up. We've run out of green paint, and I need a forest."

    menu ch4_art_question:
        rivera "Which two colors should I mix?"

        "Red and yellow":
            rivera surprised "Oh, a forest on fire! Very dramatic!"
            rivera default "That makes orange. For green, we need blue and yellow. Now you know!"

        "Blue and yellow":
            $ add_stat("creativity", 2)
            rivera happy "Yes! More yellow for spring leaves, more blue for deep shadows. Lovely!"

        "\"Who says trees have to be green?\"":
            $ add_stat("creativity", 2)
            rivera surprised "Oh!"
            rivera happy "You're right. Who {i}does{/i} say that? Purple forest it is! And when we do want green, it's blue and yellow."

        "\"Can I try a few and see?\"":
            $ add_stat("creativity", 1)
            "You make orange, then purple, then something that looks like gravy. Finally, blue and yellow turn green."
            rivera happy "And now you'll never forget it. Well done!"

    rivera default "Now paint something that makes you happy. Anything at all."

    hide rivera
    with dissolve

    "You paint for a while. It's actually turning out pretty well, until..."
    "{i}Splat.{/i}"

    show sam surprised at full_body(0.25) with dissolve

    sam surprised "Oh no. Oh no, no, no. My elbow. Your painting. I'm so sorry!"
    "There's a big blue blob right in the middle of your picture."

    menu ch4_art_blob:
        "What do you do with the blob?"

        "Turn it into something new":
            $ add_stat("creativity", 2)
            $ Sam_friendship += 0.1
            $ notify_event("Sam thinks you're a genius.", icon="images/ui/icons/relationship_positive.png")
            "You add two eyes, a tail and a tiny hat. The blob is now a whale."
            sam happy "You gave it a {i}hat{/i}. This is the best thing I've ever ruined."

        "Ask Sam to help you fix it":
            $ add_stat("creativity", 1)
            $ Sam_friendship += 0.1
            $ notify_event("Sam loves working with you.", icon="images/ui/icons/relationship_positive.png")
            "Together, you paint over the blob. Sam sneaks a tiny frog into the corner."
            sam happy "Gerald the Second."

        "\"You ruined it!\"":
            $ Sam_friendship -= 0.1
            $ notify_event("Sam feels awful.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            sam sad "I know. I'm really sorry. You can have my paper."

    show rivera happy at full_body(0.75) with dissolve
    rivera happy "Time to clean up, everyone! I'm hanging {i}all{/i} of these on the wall. Yes, even the messy ones."

    $ quest_mgr.complete_step("main_first_day", 2)

    return
