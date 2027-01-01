# game/story/ch4_4_english.rpy
# Teacher: Mr. Harris (old-fashioned, very dry sense of humour)
# Classmates: Nadia (writes mysteries, suspects everyone), Kenji (always sleepy, secretly a poet)
# Stat: charisma

default kenji_read_poem = False    # True if the player talked Kenji into reading his poem. Remembered for later chapters.

label ch4_4_english:

    scene library afternoon
    with fade

    "{b}Fourth class: English{/b}"
    "Today's lesson is in the library. A girl with a notebook is staring at you. She writes something down."

    show nadia default at full_body(0.25) with dissolve

    nadia default "New student. Arrived today. No known past. Very suspicious."
    nadia default "I'm Nadia. I write mysteries. I need to ask you a few questions."

    menu ch4_nadia_choice:
        nadia "Where were you at eight o'clock this morning?"

        "\"I'm not saying anything without my lawyer.\"":
            $ Nadia_friendship += 0.1
            $ notify_event("Nadia is writing that down.", icon="images/ui/icons/relationship_positive.png")
            nadia happy "Oh, that's {i}good{/i}. You're going in the book."

        "\"Walking to school. It's my birthday.\"":
            $ Nadia_friendship += 0.1
            $ notify_event("Nadia believes you.", icon="images/ui/icons/relationship_positive.png")
            nadia surprised "A birthday? On the first day? That's either very sweet or the perfect alibi."
            nadia happy "Happy birthday, suspect number one."

        "\"Please leave me alone.\"":
            $ Nadia_friendship -= 0.1
            $ notify_event("Nadia closes her notebook.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            nadia sad "Okay. Sorry. I was only playing."

    "On your other side, a boy in a red hoodie is fast asleep on a dictionary."

    show harris default at full_body(0.75) with dissolve

    harris default "Good afternoon. I am Mr. Harris. Back in my day, we had chalk. Now I have a remote control that does nothing."
    harris default "I see that one of you is already reading with his eyes closed."

    menu ch4_kenji_choice:
        "Mr. Harris hasn't seen who it is yet. What do you do?"

        "Gently wake him up":
            $ Kenji_friendship += 0.1
            $ notify_event("Kenji appreciates the save.", icon="images/ui/icons/relationship_positive.png")
            hide nadia
            show kenji surprised at full_body(0.25)
            with dissolve
            kenji surprised "Huh? What? The answer is seven."
            kenji happy "...Oh. Thanks. I'm Kenji. I owe you one."

        "Do nothing":
            hide nadia
            show kenji surprised at full_body(0.25)
            with dissolve
            "Mr. Harris drops a very large book on the table. {i}Bang!{/i}"
            kenji surprised "I'm awake! I'm Kenji! I was awake the whole time!"

        "\"Sir, he's over here!\"":
            $ Kenji_friendship -= 0.1
            $ notify_event("Kenji will remember that.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            hide nadia
            show kenji angry at full_body(0.25)
            with dissolve
            kenji angry "Thanks a lot. I'm Kenji, by the way. Now you know who's mad at you."

    harris default "Now that we are all with us, listen to this line."
    harris default "{i}\"The wind whispered secrets to the trees.\"{/i}"

    menu ch4_english_question:
        harris "The wind cannot really whisper. So what is the writer doing?"

        "Giving the wind a human action":
            $ add_stat("charisma", 2)
            harris happy "Precisely. We call it {b}personification{/b}. I am almost impressed."

        "Lying":
            harris surprised "Lying! Well. All writers lie a little, I suppose."
            harris default "But no. The writer is treating the wind like a person. That is called {b}personification{/b}."

        "Describing the weather":
            harris default "If the weather report sounded like this, I might actually watch it."
            harris default "The writer is treating the wind like a person. That is called {b}personification{/b}."

        "\"Making the wind feel alive?\"":
            $ add_stat("charisma", 1)
            harris default "You're close, and you said it nicely. Treating a thing like a person is called {b}personification{/b}."

    harris default "Words on a page are asleep. You have to wake them up. Who will read a poem for us?"
    "Everybody suddenly finds the floor very interesting."
    harris default "[just_player_name()]. How kind of you to volunteer."
    "You did not volunteer."

    if likes_influencing:
        "Then again, a whole room full of people is about to watch you. You sit up a little straighter."

    menu ch4_english_poem:
        "How do you read the poem?"

        "Loud and clear, with lots of feeling":
            $ add_stat("charisma", 2)
            "You look up, take a breath, and read as if every word matters. By the last line, even the clock seems quiet."
            harris happy "Well, well. The words are awake."

        "Quietly, but without giving up":
            $ add_stat("charisma", 1)
            "Your voice shakes at first. By the last line, it doesn't."
            harris happy "That took courage. Next time, let the back row enjoy it too."

        "As fast as humanly possible":
            "You finish the whole poem in four seconds. Nobody is sure what language that was."
            harris surprised "I believe we have just witnessed a speed record."

    menu ch4_kenji_poem:
        kenji default "Hey. Don't tell anyone, but... I wrote that poem. Mr. Harris found it in my desk."

        "\"It's really good. You should write more.\"":
            $ Kenji_friendship += 0.1
            $ notify_event("Kenji is hiding a smile.", icon="images/ui/icons/relationship_positive.png")
            kenji happy "...Maybe. If I stay awake."

        "\"Your secret is safe with me.\"":
            $ Kenji_friendship += 0.1
            $ notify_event("Kenji trusts you.", icon="images/ui/icons/relationship_positive.png")
            kenji happy "Good. The hoodie has a reputation."

        "\"{i}You{/i} wrote that?\"":
            $ Kenji_friendship -= 0.1
            $ notify_event("Kenji pulls his hood up.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            kenji sad "Forget I said anything."

    harris default "We have time for one more poem. Perhaps the mystery poet would like to read one to us in person?"
    "Kenji slides down in his chair. There's a folded page sticking out of his hoodie pocket."

    # The locked choice needs 5 Charisma. This class gives up to 4 points before it,
    # so only a player with a passion for influencing (who starts with 3) can get there.
    menu ch4_kenji_reading:
        "Nobody else has noticed. What do you do?"

        "Talk Kenji into reading his poem to the class" (charisma=5):
            $ kenji_read_poem = True
            "{b}[player_name()]{/b}" "It's a really good poem, Kenji. They should hear the next one from the person who wrote it."
            "{b}[player_name()]{/b}" "Look at me while you read. Forget about everyone else."
            kenji surprised "...If I faint, tell people I was napping."
            "Kenji stands up, unfolds the page, and takes a very deep breath."
            kenji default "{i}\"The moon stayed up all night again,\nand so, I think, did I.\nShe gets to call it shining.\nI just get asked why.\"{/i}"
            "For one second, it's completely silent. Then the whole library cheers."
            harris happy "In all my years, I have never allowed cheering in a library. Today, I will allow it."
            $ Kenji_friendship += 0.2
            $ notify_event("Kenji will never forget this.", icon="images/ui/icons/relationship_positive.png")
            kenji happy "They clapped. For {i}me.{/i} Thanks. I mean it."

        "Keep his secret":
            "You look at the ceiling and say nothing. Kenji pushes the page deeper into his pocket."
            harris default "No? A pity. The poet may find me whenever they are ready."
            kenji default "...Thanks for not saying anything."

    "From behind a bookshelf comes the sound of a pencil, writing very fast."

    $ quest_mgr.complete_step("main_first_day", 3)

    return
