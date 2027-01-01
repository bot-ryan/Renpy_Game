# game/story/ch4_2_science.rpy
# Teacher: Mr. Tan (patient, loves questions)
# Classmates: Theo (full of random facts), Dev (builds things that almost work)
# Stat: knowledge

# The laboratory picture is smaller than the other backgrounds, so stretch it to fill the screen
image ch4_lab = Transform("images/backgrounds/school/Science Laboratory Room Day.png", xysize=(1920, 1080))

default fixed_stirrer = False    # True if the player fixed Dev's stirrer. Remembered for later chapters.

label ch4_2_science:

    scene ch4_lab
    with fade

    "{b}Second class: Science{/b}"

    show tan happy at full_body with dissolve

    tan happy "Come in, come in! I'm Mr. Tan. There are only two rules in my lab."
    tan default "One: goggles on. Two: there are no silly questions."
    tan happy "We work in groups here. Why don't you join Theo and Dev?"

    hide tan
    show theo default at full_body(0.25)
    show dev happy at full_body(0.75)
    with dissolve

    theo happy "Hi! I'm Theo. Did you know octopuses have three hearts?"
    dev happy "He does that. I'm Dev. I build things."
    dev default "Some of them even work."

    menu ch4_theo_choice:
        theo default "Sorry, was that a strange way to say hello?"

        "\"Three hearts? Tell me more!\"":
            $ Theo_friendship += 0.1
            $ notify_event("Theo has so much to tell you.", icon="images/ui/icons/relationship_positive.png")
            theo happy "Two for the gills and one for everything else! And their blood is blue!"

        "\"A little, but I like it.\"":
            $ Theo_friendship += 0.1
            $ notify_event("Theo likes your honesty.", icon="images/ui/icons/relationship_positive.png")
            theo happy "That's the nicest way anyone has ever said yes."

        "\"Nobody cares about octopuses.\"":
            $ Theo_friendship -= 0.1
            $ notify_event("Theo feels hurt.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            theo sad "Oh. The octopuses care."

    if likes_science:
        "You look around the lab and grin. This feels like your bedroom desk, but with fewer burn marks."

    hide theo
    hide dev
    show tan default at full_body
    with dissolve

    tan default "Let's start with a guess. Here are two balls of the same size. One is heavy, one is light."

    menu ch4_science_question:
        tan "If I drop them together from this height, which one lands first?"

        "The heavy one":
            tan happy "That's what most people thought for hundreds of years! Watch closely."
            "{i}Thud.{/i} Both balls land together."
            tan default "Gravity speeds them both up by the same amount. Now you've seen it for yourself."

        "The light one":
            tan surprised "A bold guess! Let's test it."
            "{i}Thud.{/i} Both balls land together."
            tan default "Gravity speeds them both up by the same amount. That's why we test our guesses."

        "They land at about the same time":
            $ add_stat("knowledge", 2)
            "{i}Thud.{/i} Both balls land together."
            tan happy "Exactly! Gravity speeds them both up by the same amount. Well done!"

        "\"Can we just drop them and find out?\"":
            $ add_stat("knowledge", 1)
            tan happy "Now {i}that{/i} is a scientist's answer!"
            "{i}Thud.{/i} Both balls land together."
            tan default "You see? Gravity speeds them both up by the same amount."

    hide tan
    show theo default at full_body(0.25)
    show dev happy at full_body(0.75)
    with dissolve

    dev happy "While he's talking, look at this. It's an automatic stirrer. It stirs, so you don't have to!"
    "Dev plugs it in. It stirs. Then it stirs faster. Then it starts to smoke."
    dev surprised "It worked on my desk at home..."
    theo surprised "Did you know that smoke is a bad sign?"

    menu ch4_dev_stirrer:
        "The stirrer is smoking! What do you do?"

        "Throw water on it":
            "You grab a beaker of water."
            theo surprised "No! Never pour water on something that's plugged in!"
            show tan surprised at full_body with dissolve
            "Mr. Tan gets there first and switches off the power at the wall."
            tan default "Good thing Theo spoke up. Water and electricity are a dangerous mix. Power off first, always."

        "Switch off the power at the wall, then call Mr. Tan":
            $ add_stat("knowledge", 2)
            $ Dev_friendship += 0.1
            $ notify_event("Dev owes you one.", icon="images/ui/icons/relationship_positive.png")
            "You flip the switch. The stirrer coughs twice and stops."
            show tan happy at full_body with dissolve
            tan happy "Power off first, then get help. Perfect. That's exactly what to do."
            dev happy "You saved my stirrer! And possibly my eyebrows!"

        "Step back and call Mr. Tan":
            $ add_stat("knowledge", 1)
            "You pull Dev away from the table and shout for help."
            show tan default at full_body with dissolve
            "Mr. Tan switches off the power at the wall. The stirrer coughs twice and stops."
            tan default "You kept everyone at a safe distance. Well done."

    menu ch4_dev_choice:
        dev sad "Maybe I should stop building things."

        "\"What if you made it spin slower?\"":
            $ Dev_friendship += 0.1
            $ notify_event("Dev is inspired.", icon="images/ui/icons/relationship_positive.png")
            dev surprised "Slower... Of course! Version two is going to be amazing!"

        "\"Every inventor fails a few times.\"":
            $ Dev_friendship += 0.1
            $ notify_event("Dev feels encouraged.", icon="images/ui/icons/relationship_positive.png")
            dev happy "Then I must be a {i}great{/i} inventor!"

        "\"Maybe you should.\"":
            $ Dev_friendship -= 0.1
            $ notify_event("Dev is crushed.", icon="images/ui/icons/relationship_negative.png", sfx="audio/sfx/peppa-pig-fail.wav")
            dev sad "Oh. Right. Yeah."

    "Mr. Tan unplugs the stirrer and waits until it has cooled down."
    tan default "It's safe to touch now. Would anybody like to find out what went wrong?"

    # The locked choice needs 5 Knowledge. This class gives up to 4 points before it,
    # so only a player with a passion for science (who starts with 3) can get there.
    menu ch4_dev_repair:
        "The stirrer sits on the table, smelling of burnt toast. What do you do?"

        "Fix the stirrer yourself" (knowledge=5):
            $ fixed_stirrer = True
            "You open the cover and follow the wires. There. The one from the speed dial has come loose."
            "{b}[player_name()]{/b}" "The motor was getting full power the whole time. That's why it sped up and got so hot."
            "You fix the wire back in place and close the cover. Mr. Tan checks your work, nods, and plugs it in."
            "It stirs. Slowly. Smoothly. Nothing is on fire."
            theo happy "Did you know that no smoke is a good sign?"
            dev surprised "It works. Something I built actually {i}works!{/i}"
            dev happy "I'm naming it after you. Everyone, meet the [just_player_name()] 3000!"

        "Let Dev take it home to repair":
            dev default "I'll open it up tonight. Unplugged, this time."
            theo default "Did you know that most house fires start in the kitchen?"
            dev default "Then I'll do it in the garage."

    show tan happy at full_body with dissolve
    tan happy "Good work today, everyone! And Dev? Please leave the other thing in your bag with me."
    dev surprised "How did he know about the other thing?"

    $ quest_mgr.complete_step("main_first_day", 1)

    return
