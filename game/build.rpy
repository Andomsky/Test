init python:

    build.archive("scripts", "all")
    build.archive("images", "all")


    build.classify("game/**.rpyc", "scripts")
    build.classify("game/**.rpa",None)


    build.classify("game/**.jpg", "images")
    build.classify("game/**.png", "images")
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
