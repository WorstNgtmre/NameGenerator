import random
import time

vowels = [
    # Single vowels
    "a", "e", "i", "o", "u", "y", "a", "e", "i", "o", "u", "y","a", "e", "i", "o", "u", "y","a", "e", "i", "o", "u", "y","a", "e", "i", "o", "u", "y",
    # Common vowel digraphs
    "ae", "ai", "ao", "au", "ea", "ee", "ei", "eo", "eu",
    "ia", "ie", "io", "iu", "oa", "oe", "oi", "oo", "ou",
    "ua", "ue", "ui", "uo",
    # Rare/creative fantasy vowels
    "aa", "ea", "aei", "eau", "iou"
]
consonants = [
    # Single consonants
    "b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n","p", "q", "r", "s", "t", "v", "w", "x", "z","b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n","p", "q", "r", "s", "t", "v", "w", "x", "z","b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n","p", "q", "r", "s", "t", "v", "w", "x", "z",
    # Common blends
    "br", "bl", "cr", "cl", "dr", "fr", "gr", "gl",
    "pr", "pl", "tr", "tl", "st", "sl", "sp", "sm", "sn", "sw",
    "ch", "sh", "th", "wh", "wr", "sk", "sc", "scr", "spr", "str",
    # Rare/fantasy clusters
    "vr", "vl", "zr", "zl", "qh", "kr", "kn", "gh", "hr", "ph", "rh",
    "mm", "nn", "rr", "ss", "ff", "kk"
]

while True:
    sylables= input("Amount of sylables desired for name creation or e(x)it: ")
    if sylables.lower() == "x":
        break
    while sylables.isdigit() == False:
        sylables= input("Amount of sylables desired for name creation: ")
    sylables = int(sylables)

    name = ""
    if random.random() < 0.3 and sylables != 1:
        name += random.choice (vowels)
        sylables -= 1

    for i in range(sylables):
        name += random.choice(consonants)
        name += random.choice(vowels)
        time.sleep(0.001)
        
    print(name.capitalize())