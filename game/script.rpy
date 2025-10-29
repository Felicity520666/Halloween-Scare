define w = Character("Walter", color="#1E48B9")
define k = Character("Kids")
define e = Character("Edith", color="#FF9CC9")
# The game starts here.
image big = "big.png"
image happy kids = "happy kids.png"
image sad kids = "sad kids.png"
image walter unhappy = "walter_unhappy.png"
image walter normal = "walter_normal.png"
image walter happy = "walter_happy.png"
image edith = "Edith.png"
image office = "office.png"
image gost = "gost.png"
image wizard normal = "wizard normal.png"
image wizard happy = "wizard happy.png"
image wizard unhappy = "wizard unhappy.png"
image flashlight = "flashlight.png"
image nvwu road = "wizard road.png"
image gui road = "gost road.png"
image without flashlight = "without flashlight.png"
image the end = "the end.png"
transform tiny:
    zoom 0.55                # scale (0.55 = 55% size). Adjust to taste.
    xalign 0.88             # horizontal position (0.0 left .. 1.0 right)
    yalign 0.99              # vertical position (0.0 top .. 1.0 bottom)

# Small variants for left/center placement used elsewhere in the script.
transform smallleft:
    zoom 0.55
    xalign 0.02
    yalign 0.99

# Reusable impact effect: punch-zoom then a slow, gentle shake

# then in label start, before showing Walter

label start:
    play music "mysterious-halloween-music-116551.mp3" fadeout 1 volume 0.25
    play sound "kids-long-74268.mp3" volume 1.0

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    show big with dissolve
    pause 3.0
    scene office with dissolve
    pause 3.0
    show walter unhappy  at tiny with dissolve
    # These display lines of dialogue. Start speaking.
    w "Ugh, those laughs... I can't stand them!"
    w "What's there to laugh about? What makes them so happy? I just don't get how they see life as so colorful and full of joy."
    w "That annoying laughter is my enemy - and those silly, playful people are ALL my enemies!"
    w "I hate those funny people - I don't want them anywhere near me."
    show walter happy
    show edith behind walter with dissolve
    w "But luckily, I have a daughter, Edith, who's just like me."
    w "She's a composed little lady, unlike those foolish girls. She understands me better than anyone."
    show walter happy
    hide edith with dissolve
    w "Oh, my sweet girl - I can't wait to get home to her."
    play sound "jordan-laugh-cut3-105467.mp3"
    show walter unhappy
    w "But before I can get to her, I have to wade through those ridiculous Halloween decorations - ugh!"
    show walter happy
    w "It's not that I hate Halloween - I actually enjoy the dark, eerie vibe."
    show walter unhappy
    w "But trick-or-treating? Really? Laughing and skipping through haunted streets? That's such a bizarre combination!"
    play sound "children-giggling-kids-laughing-hd-378111.mp3"
    show walter normal
    w "So what now? Sneak through some creepy, deserted alley, or face the candy-fueled madness of the main road?"
    w "Which way should I take?"
    menu:
        "Quiet, deserted alleyway":
            jump alley

        "Main road":
            jump main_road

    label alley:
        play music "mysterious-alley.mp3" fadeout 1 volume 0.25
        show walter normal
        w "I don't want to spoil the eerie vibe of the night by walking past those playful kids, so I guess I'll take the quiet alley instead."
        w "But it'll be really dark since there aren't any streetlights. Should I bring a flashlight?"
        menu:
            "Yes, bring a flashlight.":
                jump flashlight

            "No, just go without it.":
                jump without_flashlight
        return

    label main_road:
        play music "main road.mp3" fadeout 1 volume 0.25
        show walter normal
        w "The alley feels too dangerous; I'll just stick to the main road."
        w "But should I wear a costume?"
        menu:
            "Yes, it's Helloween!":
                show walter normal
                w "Yeah, I'll wear a scary costume to give the kids a fright."
                show walter happy
                w "I'll let them know the true essence of Halloween."
                hide walter happy with dissolve
                show wizard normal at left with dissolve
                show gost at right with dissolve
                w "But which one should I wear: the secret and unknowable wizard costume or the scary, terrible ghostly one?"
                menu:
                    "mysterious wizard costume":
                        jump wizard
                    "terrifying ghostly costume":
                        jump gost
                                

            "No, that's too childish...":
                show walter unhappy
                w "Heh, wearing a costume feels so silly..."
                w "I'am certainly not going to dress up like those foolish kids."
                jump without_costume
        return
    label without_costume:
        scene normal road with dissolve
        play sound "children-giggling-kids-laughing-hd-378111.mp3"
        pause 5.0
        jump nome 
    label wizard:
        hide wizard normal with dissolve
        hide gost with dissolve
        show walter happy with dissolve
        w "Alright, I choose the dark purple mystery wizard. Let them witness the depth of my darkness."
        hide walter happy with dissolve
        scene nvwu road with dissolve
        play sound "children-giggling-kids-laughing-hd-378111.mp3"
        pause 5.0
        show happy kids at tiny with dissolve
        play sound "cute-child-giggle-383731.mp3"
        k "Hey! Nice costume! Haha!"
        hide happy kids with dissolve
        play sound "male-angry-growl-6932.mp3"
        show wizard unhappy at smallleft with dissolve
        w "Are you kidding me?! Go away stupid kids! I'm not playing around!"
        show sad kids at tiny with dissolve
        k "S-s-sorry... sniff wuwuwu..."
        hide sad kids with dissolve
        show wizard happy at smallleft with dissolve
        play sound "laugh-105488.mp3"
        w "Hmph, pathetic little fools. Haha, I've clearly taught them a lesson!"
        jump zome
    
    label gost:
        hide wizard normal with dissolve
        hide gost with dissolve
        show walter happy with dissolve
        w "I'm going with the bloody, ghostly head—let them witness the true terror of Halloween."
        hide walter happy with dissolve
        scene gui road with dissolve 
        play sound "children-giggling-kids-laughing-hd-378111.mp3"
        pause 5.0
        play sound "cute-child-giggle-383731.mp3"
        show happy kids at tiny with dissolve
        k "Hey! Nice costume! Haha!"
        play sound "male-angry-growl-6932.mp3"
        show gost at smallleft with dissolve
        w "Are you kidding me?! Go away stupid kids! I'm not playing around!"
        hide happy kids
        show sad kids at tiny with dissolve
        k "S-s-sorry... sniff wuwuwu..."
        hide sad kids with dissolve
        show gost at smallleft with dissolve
        play sound "laugh-105488.mp3"
        w "Hmph, pathetic little fools. Haha, I've clearly taught them a lesson!"
        jump gome

    label flashlight:
        show flashlight with dissolve
        play sound "footsteps.mp3"
        pause 8.0
        jump nome

    label without_flashlight:
        show without flashlight with dissolve
        play sound "footsteps.mp3"
        pause 8.0 
        jump nome

label nome:
    scene normal door with dissolve
    play music "footsteps.mp3" fadeout 0.3
    pause 5.0
    scene normal party with dissolve
    play music "halloween-kids-background-music-417482.mp3"
    pause 2.0
    show walter unhappy at tiny with dissolve
    w "E-Edith… i-is that you? Wha—what's happening...?"
    show edith happy at smallleft with dissolve
    play sound "girl-laugh-149491.mp3"
    e "Relax, Daddy! It's Halloween — your favorite creepy holiday, if I'm not mistaken! Come celebrate with us~"
    show walter normal at tiny with dissolve
    play music "sad-strings-with-pensive-piano-background-loop-376061 8.23.01 PM.mp3" fadeout 1 
    w "Why? You having f-fun? Oh—hah... that word! But that's my enemy..."
    show walter unhappy at tiny with dissolve
    w "Oh my, oh my... I've been trying to hold back the laughter all this time... but now it's here. And most creepily... it's in my daughter's heart."
    show walter normal at tiny with dissolve
    play sound "sigh-103855.mp3"
    w "So... that means... you're my enemy too, Edith..."
    show edith teach at smallleft with dissolve
    e "No, dad, you're wrong..."
    show edith happy at smallleft with dissolve
    e "I'm not your enemy. Those warm, happy feelings — they're not your enemy either. See? They're like our light."
    show edith unhappy
    play sound "girl-sighs-80765.mp3"
    e "The real enemy is the emptiness, the one that takes your energy away. It's closer than you think, and stronger than you know. It's what's making you feel bad."
    show edith norml at smallleft with dissolve
    e "So, Dad, open your eyes. See your real enemy — and do what's right."
    play music "happy-logo-13397.mp3"
    scene the end with dissolve
    pause 5.0
    return
   
label zome:
    scene wizard door with dissolve
    play music "footsteps.mp3" fadeout 0.3
    pause 5.0
    scene wizard party with dissolve
    play music "halloween-kids-background-music-417482.mp3"
    pause 2.0
    show wizard unhappy at tiny with dissolve
    w "E-Edith… i-is that you? Wha—what's happening...?"
    show edith happy at smallleft with dissolve
    play sound "girl-laugh-149491.mp3"
    e "Relax, Daddy! It's Halloween — your favorite creepy holiday, if I'm not mistaken! Come celebrate with us~"
    show wizard normal at tiny with dissolve
    play music "sad-strings-with-pensive-piano-background-loop-376061 8.23.01 PM.mp3" fadeout 1 
    w "Why? You having f-fun? Oh—hah... that word! But that's my enemy..."
    show wizard unhappy at tiny with dissolve
    w "Oh my, oh my... I've been trying to hold back the laughter all this time... but now it's here. And most creepily... it's in my daughter's heart."
    show wizard normal at tiny with dissolve
    play sound "sigh-103855.mp3"
    w "So... that means... you're my enemy too, Edith..."
    show edith teach at smallleft with dissolve
    e "No, dad, you're wrong..."
    show edith happy at smallleft with dissolve
    e "I'm not your enemy. Those warm, happy feelings — they're not your enemy either. See? They're like our light."
    show edith unhappy
    play sound "girl-sighs-80765.mp3"
    e "The real enemy is the emptiness, the one that takes your energy away. It's closer than you think, and stronger than you know. It's what's making you feel bad."
    show edith norml at smallleft with dissolve
    e "So, Dad, open your eyes. See your real enemy — and do what's right."
    play music "happy-logo-13397.mp3"
    scene the end with dissolve
    pause 5.0
    return
label gome:
    scene ghost door with dissolve
    play music "footsteps.mp3" fadeout 0.3
    pause 5.0
    scene ghost party with dissolve
    play music "halloween-kids-background-music-417482.mp3"
    pause 2.0
    show gost at tiny with dissolve
    w "E-Edith… i-is that you? Wha—what's happening...?"
    show edith happy at smallleft with dissolve
    play sound "girl-laugh-149491.mp3"
    e "Relax, Daddy! It's Halloween — your favorite creepy holiday, if I'm not mistaken! Come celebrate with us~"
    show gost at tiny with dissolve
    play music "sad-strings-with-pensive-piano-background-loop-376061 8.23.01 PM.mp3" fadeout 1 
    w "Why? You having f-fun? Oh—hah... that word! But that's my enemy..."
    w "Oh my, oh my... I've been trying to hold back the laughter all this time... but now it's here. And most creepily... it's in my daughter's heart."
    play sound "sigh-103855.mp3"
    w "So... that means... you're my enemy too, Edith..."
    show edith teach at smallleft with dissolve
    e "No, dad, you're wrong..."
    show edith happy at smallleft with dissolve
    e "I'm not your enemy. Those warm, happy feelings — they're not your enemy either. See? They're like our light."
    show edith unhappy
    play sound "girl-sighs-80765.mp3"
    e "The real enemy is the emptiness, the one that takes your energy away. It's closer than you think, and stronger than you know. It's what's making you feel bad."
    show edith norml at smallleft with dissolve
    e "So, Dad, open your eyes. See your real enemy — and do what's right."
    play music "happy-logo-13397.mp3"
    scene the end with dissolve
    pause 5.0
    return