# game/story/ch4_5_sports.rpy
# Teacher: Coach Reed (loud, cheerful, never sits down)
# Classmates: Marcus (turns everything into a race), Zara (a dancer with endless energy)
# Stat: fitness

default Marcus_friendship = 0.2
default Zara_friendship = 0.2

label ch4_5_sports:

    scene athletics track afternoon
    with fade

    "{b}Last class: P.E.{/b}"

    show reed happy at full_body with dissolve

    reed happy "WELCOME TO P.E.! I'm Coach Reed! This is my indoor voice!"
    "You are outdoors."

    if likes_sports:
        "You bounce on your toes. {i}Finally.{/i} A class that doesn't have a chair."
    elif likes_games:
        "You look at the track. In your games, running only takes one thumb."

    reed default "We're running a full lap today. But first, a question!"

    menu ch4_sports_question:
        reed "What do we do before we run?"

        "Warm up":
            $ add_stat("fitness", 2)
            reed happy "YES! Warm muscles move better and get hurt less! Somebody give this kid a whistle!"

        "Eat a big lunch":
            reed surprised "Champ, no! You'll meet that lunch again on the second bend!"
            reed default "We {b}warm up{/b}. Warm muscles move better and get hurt less."

        "Stretch a little and drink some water":
            $ add_stat("fitness", 1)
            reed happy "Good start! Water is great! Now add some light jogging, and that's a proper warm-up!"

        "Start running and hope":
            reed surprised "I admire the spirit! Not the plan!"
            reed default "We {b}warm up{/b}. Warm muscles move better and get hurt less."

    hide reed
    show zara happy at full_body(0.25)
    show marcus default at full_body(0.75)
    with dissolve

    zara happy "Hi, I'm Zara! I'm leading the warm-up today, and it's a dance. No, you can't say no."

    menu ch4_zara_choice:
        "Zara holds out her hand. The whole class is watching."

        "Dance like nobody's watching":
            $ Zara_friendship += 0.1
            $ notify_event("Zara loves your energy.", icon="images/ui/icons/relationship_positive.png")
            zara happy "YES! What do you even call that move?"
            "{b}[player_name()]{/b}" "I think I tripped."

        "\"Can you teach me the steps?\"":
            $ Zara_friendship += 0.1
            $ notify_event("Zara is happy to teach you.", icon="images/ui/icons/relationship_positive.png")
            zara happy "Of course! Left, right, clap, turn. See? You've got it!"

        "\"Dancing isn't a real sport.\"":
            $ Zara_friendship -= 0.1
            $ notify_event("Zara is offended.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            zara angry "Try it for an hour, then say that again. If you can still breathe."

    marcus happy "I'm Marcus. I've won every race since I was six. So, you and me. One lap."
    marcus default "No pressure. Actually, a little pressure."

    hide zara
    hide marcus
    show reed happy at full_body
    with dissolve

    reed happy "Runners ready? Remember, it's a {i}full{/i} lap!"

    menu ch4_sports_race:
        "What's your plan for the race?"

        "Sprint as fast as you can from the start":
            "You fly off the line! You're winning! You're unstoppable!"
            "...You're out of breath by the first bend. Three people and a pigeon overtake you."
            reed default "Great heart, champ! Next time, save some of it for the end!"
            "But you don't give up. Bit by bit, you claw your way back."

        "Start steady and save energy for the end":
            $ add_stat("fitness", 2)
            "You let the others rush ahead. One by one, they slow down. One by one, you pass them."
            reed happy "THAT is how you run a lap! Beautiful pacing!"

        "Copy whatever Marcus does":
            $ add_stat("fitness", 1)
            "You stay right behind Marcus, step for step. His pace is tough, but you hang on."
            reed happy "Learning from the best! Smart!"

    "On the last bend, it's just you and Marcus, side by side. Suddenly, his foot slips, and he goes down hard."

    hide reed
    show marcus sad at full_body(0.75)
    with dissolve

    menu ch4_marcus_choice:
        "The finish line is right there. What do you do?"

        "Stop and help him up":
            $ Marcus_friendship += 0.2
            $ notify_event("Marcus won't forget that.", icon="images/ui/icons/relationship_positive.png")
            marcus surprised "What are you doing? You were about to win!"
            "You cross the line together, in last place. The whole class cheers anyway."
            marcus happy "Okay. You're officially my rival. That's a compliment."

        "Finish the race, then run back to him":
            $ Marcus_friendship += 0.1
            $ notify_event("Marcus respects that.", icon="images/ui/icons/relationship_positive.png")
            "You cross the line first, then turn straight around."
            marcus happy "You won, and you came back. I can't even be mad. Rematch tomorrow."

        "Cheer about your win":
            $ Marcus_friendship -= 0.1
            $ notify_event("Marcus is not impressed.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            "You cross the line first and do a victory dance. Nobody joins in."
            marcus angry "Enjoy it. I'm fine, by the way. Thanks for asking."

    show reed happy at full_body(0.25) with dissolve
    reed happy "That's it for today! Drink some water! Be proud of yourselves! I KNOW I AM!"

    $ quest_mgr.complete_step("main_first_day", 4)

    return
