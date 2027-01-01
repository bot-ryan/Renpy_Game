# game/story/ch4_5_sports.rpy
# Teacher: Coach Reed (loud, cheerful, never sits down)
# Classmates: Marcus (turns everything into a race), Zara (a dancer with endless energy)
# Stat: fitness

default Marcus_friendship = 0.2
default Zara_friendship = 0.2
default beat_marcus = False    # True if the player won the race. Remembered for later chapters.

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

    "On the last bend, it's just you and Marcus, side by side. The finish line is right there."

    hide reed
    show marcus default at full_body(0.75)
    with dissolve

    # Winning needs 5 Fitness. This class gives up to 4 points before the race ends,
    # so only a player with a passion for sports (who starts with 3) can get there.
    menu ch4_race_finish:
        "How do you finish the race?"

        "Pull ahead of Marcus and win" (fitness=5):
            $ beat_marcus = True
            "Your legs still have something left. One step ahead. Two steps. You cross the line first!"
            marcus surprised "What just happened? That has {i}never{/i} happened!"

        "Run as hard as you can":
            "You push. He pushes harder. Marcus crosses the line one step ahead of you."
            marcus happy "Still undefeated! But you made me work for it."

    "Then his foot slips, and he goes down hard."

    menu ch4_marcus_choice:
        marcus sad "Ow. Ow, ow, ow. My knee."

        "Help him up":
            $ Marcus_friendship += 0.2
            $ notify_event("Marcus won't forget that.", icon="images/ui/icons/relationship_positive.png")
            "You pull him to his feet, and he leans on your shoulder all the way to the bench."
            marcus happy "Okay. You're officially my rival. That's a compliment."

        "\"Good race. Rematch tomorrow?\"":
            $ Marcus_friendship += 0.1
            $ notify_event("Marcus respects that.", icon="images/ui/icons/relationship_positive.png")
            marcus happy "You're on. Give my knee one night."

        "Do a victory dance" if beat_marcus:
            $ Marcus_friendship -= 0.1
            $ notify_event("Marcus is not impressed.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            "You dance around the finish line. Nobody joins in."
            marcus angry "Enjoy it. I'm fine, by the way. Thanks for asking."

        "\"That's what you get for winning.\"" if not beat_marcus:
            $ Marcus_friendship -= 0.1
            $ notify_event("Marcus is not impressed.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            marcus angry "Wow. I've met nicer sore losers."

    show reed happy at full_body(0.25) with dissolve
    reed happy "That's it for today! Drink some water! Be proud of yourselves! I KNOW I AM!"

    $ quest_mgr.complete_step("main_first_day", 4)

    return
