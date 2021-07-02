screen day:
    text ("Day %d" %day):
        xpos 5
        ypos 20
        font "Benegraphic.ttf"

    imagebutton idle ("gui/button/donate.png") hover ("gui/button/donate_hov.png") xpos 850 ypos 50 action OpenURL("https://www.patreon.com/vivigame")
    imagebutton idle ("gui/button/home.png") hover ("gui/button/home_hov.png") xpos 850 ypos 100 action OpenURL("https://thaovyletruong.wixsite.com/vivi/copy-of-home")

screen stat:
    text ("Energy: %d" % ene):
        xpos 10
        ypos 50

    text ("Water: %d" % water):
        xpos 10
        ypos 75

    text ("Food: %d" % food):
        xpos 10
        ypos 100

    text ("Pride: %d" % pride):
        xpos 10
        ypos 125

    text ("Psyche: %d" % mental):
        xpos 10
        ypos 150

    text ("Cleaniness: %d" % clean):
        xpos 10
        ypos 175
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
