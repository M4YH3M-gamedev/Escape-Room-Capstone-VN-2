# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character('[playername]', color="#FFFFFF")
define y = Character('Yuuki', color="#AC4FC3")
define b = Character('Ben', color="#AF5118")
define m = Character('Michael', color="#34269F")

image Michael default = "Michael default.png"
image Yuuki default = "Yuuki default.png"
image Ben default = "Ben default.png"

image Michael thinking = "Michael thinking.png"
image Michael dissapointed = "Michael dissapointed.png"
image Michael upset = "Michael upset.png"

image Ben cheery = "Ben cheery.png"
image Ben nervous = "Ben nervous.png"
image Ben unamused = "Ben unamused.png"

image Yuuki freakingout = "Yuuki freaking out.png"
image Yuuki nervous = "Yuuki nervous.png"
image Yuuki surprised = "Yuuki surprised.png"

image bg room main = "bg room main.png"
image bg door = "bg door.png"
image bg bookcase = "bg bookcase.png"
image bg safe dial = "bg safe dial.png"
image bg table and vase = "bg table and vase.png"
image bg tbc = "bg tbc.png"

image red_bookmark = "red bookmark.png"
image code = "code.png"
image fake_flower = "fake flower.png"
image key = "key.png"

screen safe_dial_0():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1040, 141, 63, 78) action Jump("number_select_0")
        
screen safe_dial_1():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1556, 284, 80, 90) action Jump("number_select_1")

screen safe_dial_2():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1303, 913, 110, 85) action Jump("number_select_2")

screen safe_dial_3():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1629, 564, 79, 74) action Jump("number_select_3")

screen safe_dial_4():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1556, 284, 80, 90) action Jump("number_select_5")


label number_select_0:
    "You twist the dial to 0 and press down."
    call screen safe_dial_1

label number_select_1:
    "You twist the dial to 2 and press down."
    call screen safe_dial_2

label number_select_2:
    "You twist the dial to 5 and press down."
    call screen safe_dial_3

label number_select_3:
    "You twist the dial to 3 and press down."
    call screen safe_dial_4

label number_select_5:
    "You twist the dial to 2 and press down."
    call screen code_entered


screen code_entered():
    add "images/bg safe dial.png"
    imagemap:
        ground "images/bg safe dial.png"
        hotspot (1075, 453, 277, 234) action Jump("continue") tooltip "Press to unlock."
    
        $ tooltip = GetTooltip()

        if tooltip:
            text "[tooltip]" xalign 0.5 yalign 0.5

screen open_door():
    add "images/bg door.png"
    imagemap:
        ground "images/bg door.png"
        hotspot (1167, 712, 30, 47) action Jump("tbc") tooltip "There's a spot for this key to go."

        $ tooltip = GetTooltip()

        if tooltip:
            text "[tooltip]" xalign 0.5 yalign 0.5

label tbc:
    scene bg tbc
    play sound "door_unlocking.mp3"
    "See you next chapter!"
    return
# The game starts here.

label start:

    play music "bg_music.mp3"

    # ACT 1 - Introduction

    scene bg room main
    with fade

    show Michael default
    with dissolve
    

    "Hello there!"

    "You must be the fourth party member!"

    show Michael thinking
    with None

    "I wonder why we {i}HAD{/i} to have a fourth, but I digress."

    show Michael default at right with move

    "Either way, welcome to the group!"

    m "My name is Michael."

    m "I'm a manager at a local bank."

    m "and you might be?"

    $ playername = renpy.input("Your name is: ", length=18)
    $ playername = playername.strip()
    if playername == "":
        $playername = "You"

    p "My name is [playername]. Pleased to meet you."

    m "Nice to meet you, [playername]."

    "Who are you talking to Michael?"

    show Yuuki default at left
    with dissolve

    "Oh! You must be the fourth player they were bitching about us needing."

    "Sorry... That sounded rude."

    y "I'm Yuuki."

    p "Nice to meet you. I'm [playername]."

    y "It's nice to meet you too... {size=-15} I guess."

    show Michael dissapointed at right
    with None

    m "Yuuki, please be kind to our guest."

    y "I was!"

    m "Sure..."

    show Michael default at right
    with None

    m "Anyways, while we're at it, I should probably have our other group member come introdcuce himself."

    m "Ben! Get over here, would you?!"

    hide Yuuki default
   
    show Ben default at left
    with dissolve

    b "Sorry, got distracted."

    m "Doing what?"

    b "..."

    b "Admiring the wallpaper..."

    show Michael dissapointed at right
    with None

    m "of course."

    show Michael default at right
    with None

    hide Ben default
    with dissolve

    m "Well, now that you're here, we may as well begin."

    p "Sure thing!"

    hide Michael default

    "You hear the door close behind you."

    play sound "door_closing.mp3"

    scene bg door
    with fade

    "{i}*click*{/i}"

    play sound "door_unlocking.mp3"

    scene bg room main
    with fade

    show Michael default
    with dissolve

    m "Well. No going back now!"

    m "Let's do this!"

    "Everyone seems excited. Maybe you should be too."

    show Michael default at right with move

    show Yuuki nervous at left
    with dissolve

    # ACT 2

    y "Well. Where do we start?"

    show Ben default
    with dissolve

    b "Look around! What looks most helpful?"
    b "Or suspicious?"

    hide Ben default

    show Yuuki freakingout at left
    with None

    y "Don't ask me! How am I supposed to know!"

    m "Don't be so cynical, Yuuki!"
    m "The game has barely even started!"

    show Yuuki default at left
    with None

    y "Sorry. I'm working on it."

    m "I know."

    hide Michael default
    with fade
    hide Yuuki default
    with fade

    "Everyone just stands around doing nothing."
    "The air of the room is filled with awkward silence."

    show Yuuki default
    with dissolve

    y "Well if nobody's going to do anything then I'll just sit over here."
    y "At least until you guys can get your shit together."

    hide Yuuki default
    with fade

    "She walks over to the corner of the room and plops down rather aggressively into the red armchair."

    y "OW!"

    "She practically jumps out of the seat."

    show Michael upset at right
    with dissolve

    m "What happened?!"

    p "You good, Yuuki?"

    show Yuuki freakingout at left
    with dissolve

    y "It's not MY fault!"

    y "I sat on something pokey!"

    show Michael thinking at right
    with None

    m "Interesting."

    m "[playername], check the chair would you?"

    p "Why me?"

    hide Michael thinking
    with fade

    hide Yuuki freakingout
    with fade

    "..."
    "No one's going to respond. Great."

    "Guess I have to do what they say."

    "What a weird group."

    scene bg armchair
    with fade

    "Inspecting the armchair, nothing seems off."

    scene bg room main
    with fade

    p "Yuuki."

    show Yuuki default
    with dissolve

    y "What's up?"

    p "You said you sat on something pokey?"

    y "Yeah. Are you deaf?"

    p "No. Just clarifying."

    y "Sure..."

    p "Where did it poke you?"

    y "On my right leg."

    p "Be more specific. Where on your right leg?"

    y "Why does that matter?"

    p "So we can pinpoint where whatever poked you might be."

    y "Why is that important?"

    y "It was probably just a pin of some sort."

    p "Better to check than not."

    p "Even if it's nothing, just making sure no one else gets poked."

    y "Fine. Whatever you say."

    y "I'm sure it's nothing."

    hide Yuuki default
    with fade

    scene bg armchair
    with fade

    "You inspect the side of the armchair where she said something poked her."
    "At first, you don't see anything."

    p "Help me out, would you guys?"

    menu choose_player:
        "Michael":
            p "Michael, help me look, would you?"
            m "Sure thing."
            "Michael takes a closer look at the armchair."
            m "I think I found something!"
            
        "Ben":
            p "Ben, help me look, would you?"
            b "Why me?"
            p "Because you haven't done much yet."
            b "Fair enough..."
            "Ben takes a closer look at the armchair."
            b "There's something tucked between the arm and cushion here."
        "Yuuki":
            p "Yuuki, help me look, would you?"
            y "Why?"
            p "Because you're the one who sat here."
            y "Whatever."
            "Yuuki inspects the armchair."
            y "Well, it's not a pin, but I found something."
    label after_ask:
        p "What is it?"
        "At closer inspection, it looks like the item pulled from between the armchair cushions is a bookmark."

    default inventory = []

    $ inventory.append("red_bookmark")

    show red_bookmark
    with None

    "Red bookmark was added to your inventory."

    # ACT 3

    scene bg room main

    show Michael thinking
    with dissolve

    m "Interesting."

    show Michael thinking at right with move

    show Yuuki default at left
    with dissolve

    y "Did someone drop this?"

    show Ben cheery
    with dissolve

    b "I think it might be a clue!"

    m "Hmmm... I think you're right, Ben."

    hide Ben cheery
    with None

    show Ben nervous
    with None

    b "But what does it mean?"

    m "I don't know."

    p "Well, there is a bookcase over there."

    p "Maybe it could have something to do with that."

    hide Michael thinking
    with None
    
    show Michael default at right
    with None

    m "Great thinking, [playername]!"

    m "Let's go check over there!"

    scene bg bookcase

    show Yuuki freakingout at left
    with None

    y "There's so many books!"

    y "Where do we even start?"

    hide Yuuki freakingout
    with dissolve

    show red_bookmark
    with dissolve


    show Ben default at left
    with dissolve

    b "Well, there's an 82 written on the bottom of it."

    b "Maybe it's a page number?"

    hide red_bookmark
    with dissolve

    hide Ben default
    with None

    show Michael default
    with dissolve

    m "Good thinking, Ben!"

    hide Michael default
    with None

    show Yuuki freakingout at left
    with None

    y "But are we {i}really{/i} going to check {i}EVERY{/i} page of {i}EVERY{/i} book?"

    hide Yuuki freakingout
    with None

    show Michael thinking at right
    with None

    m "That {i}would{/i} be difficult."

    hide Michael thinking
    with None

    p "Maybe the color of the bookmark has something to do with it?"

    show Michael thinking at right
    with None

    m "What do you mean by that, [playername]?"

    hide Michael thinking
    with None

    show red_bookmark
    with dissolve

    p "I mean, the bookmark is red,"

    p "And there are several red books that look like they're the same shade as it."

    hide red_bookmark
    with dissolve

    p "Just a hunch."

    show Michael default at right
    with None

    m "Smart!"

    show Yuuki default at left
    with None

    y "That would certainly narrow it down."

    m "Let's try that!"

    hide Yuuki default
    with None

    m "Everyone grab a red book at look at page 82!"

    hide Michael default
    with dissolve

    "Everyone grabbed a red book and started flipping through."


    show Yuuki default at left
    with None

    y "Huh. That's so wierd..."

    show Ben nervous
    with None

    b "Are you seeing what I'm seeing?"

    y "All of the covers are blank and the text inside is all lorem ipsum nonsense."

    show Michael thinking at right
    with None

    m "Guess they couldn't afford real books."

    b "Probably not, but who would go to the extent of creating fake ones?"

    m "I don't know. But it's just an escape room, so it doesn't really matter."

    b "You're right."

    hide Michael thinking
    with None

    hide Ben nervous
    with None

    hide Yuuki default
    with None

    p "Guys! I think I found something!"

    m "Good job, [playername]! What is it?"

    p "I found this piece of paper tucked in between pages 82 and 83 of this book!"

    show code
    with dissolve

    show Yuuki surprised at left
    with dissolve

    y "What does it say?"

    p "It just has a bunch of numbers on it."

    show Ben nervous at right
    with dissolve

    b "Huh. Like a code or something?"

    p "Probably."

    $ inventory.append("code")

    "Code was added to your inventory."

    hide Ben nervous
    with None

    hide Yuuki surprised
    with None

    hide code
    with dissolve

    show Michael thinking at right
    with None

    m "But what would would it be a code to?"

    show Yuuki nervous at left
    with None

    y "I'm not sure..."

    show Ben unamused
    with None

    b "Maybe the only thing with a code to it."

    m "And that is?"

    b"..."

    b "The safe, duh."

    show Michael upset at right
    with None

    m "I knew that."

    hide Michael upset
    with None

    hide Yuuki nervous
    with None

    hide Ben unamused
    with None


    scene bg room main

    p "Well, we'd better take a look. I have a feeling we're running out of time."



    scene bg safe dial

    p "You're right Ben."

    show code
    with dissolve

    p "The numbers on the paper are in the same font as on the safe dial."

    hide code
    with dissolve

    b "See? What did I tell you guys?"

    y "We weren't doubting you!"

    b "I never said you were!"

    p "Guys! Focus!"

    p "We need to enter the code."



    show code at left
    with dissolve

label safe_dial:

    call screen safe_dial_0


label continue:

    "{i}*CLICK*{/i}"

    play sound "click_sfx.mp3"

    hide code
    with dissolve

    p "AH! It opened!"

    m "Well what's in there?"

    p "It's a..."

    p "A fake flower?"

    show fake_flower
    with dissolve

    $ inventory.append("fake_flower")

    "Fake Flower was added to your inventory."

    scene bg room main

    show Michael thinking
    with None

    m "But what is it doing in the safe?"

    show Michael thinking at right with move

    show Yuuki freakingout at left
    with None

    y "I thought it would be the key!"

    show Ben unamused
    with None

    b "I thought so too."

    b "But that would be too easy, wouldn't it?"

    m "But what do we do with a fake flower?"

    hide Michael thinking
    with None

    hide Yuuki freakingout
    with None

    hide Ben unamused
    with None

    show fake_flower
    with dissolve

    p "It's not JUST a fake flower."

    m "What do you mean by that?"

    p "It has a small hook on the end of the stem."

    p "Maybe that's useful for something?"

    hide fake_flower
    with dissolve

    show Michael thinking at right
    with None
    
    m "Well, let's look around."

    m "What haven't we examined that a flower or a hook could be useful for?"

    hide Michael thinking
    with None

    "You all look around the room."

    "What else have you not inspected?"

label menu_label:
    menu room_check:

        "Armchair":
            "You've already inspected the armchair."
            jump menu_label
        "Bookcase":
            "You've already inspected the bookcase."
            jump menu_label
        "Safe":
            "You just cracked the safe. It's empty."
            jump menu_label
        "Table and Vase":
            "There's a vase sitting on the table. Perhaps that's useful?"
            jump table_inspect

    label table_inspect:
        p "Could the vase be hiding something? We haven't checked it for anything yet."

    show Michael default
    with None

    m "Good Thinking!"

    hide Michael default
    with None

    show Ben default
    with None

    b "We should see if there's anything in there."

    scene bg table and vase

    "You grab the vase and try to lift it."

    "It won't budge."

    p "Huh. I can't pick it up."

    show Ben nervous
    with None

    b "Is it too heavy or something?"

    hide Ben nervous
    with None

    "Ben tries lifting it."

    "He fails."

    show Ben nervous
    with None

    b "Huh. It must be mounted to the table."

    show Ben nervous at right 
    with move

    show Yuuki nervous at left
    with None

    y "That's suspicious. There's definetely something in there."

    p "Maybe that's what the flower's for?"

    hide Ben nervous
    with None

    hide Yuuki nervous
    with None

    show fake_flower
    with dissolve

    "You stick the end of the flower stem into the vase."

    "*Jingle*"

    play sound "keys_jingle.mp3"

    hide fake_flower
    with dissolve

    p "I hear something moving around!"

    p "It sounds metal..."

    show Michael default
    with None

    m "Maybe it's the key!"

    hide Michael default
    with None

    "You wrestle with trying to get whatever it is out of the vase."

    "It takes a while, but finally..."

    p "I got it!"

    "You carefully pull out the item."

    show key
    with dissolve

    p "Score!"

    hide key
    with dissolve

    show Michael default
    with None

    m "Great job, [playername]!"

    m "Now let's get out of here!"

    m "I'll give you the honors."

    m "Mostly because you're the one who found it."

    scene bg door

    "You found the key."

    "Time to get out of here and away from these wierdos."

   

label open_door:
    call screen open_door



    


    # This ends the game.

    return
