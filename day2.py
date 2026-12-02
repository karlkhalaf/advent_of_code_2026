#____________________________________________________
#________________ PART 1 ____________________________
#____________________________________________________

def count_distance(txt):
    d = 0
    steps = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

    for text in txt.splitlines():
        for i, step in enumerate(text):
            if i == 0 and step == 'r':
                d += 6
                continue
            if i == 0:
                d += steps[step] - 1
                continue
            if steps[step] - steps[text[i-1]] > 0:
                d += steps[step] - steps[text[i-1]]
            else:
                d += steps[step] - steps[text[i-1]] + 6

    return d

with open("day2.txt", "r") as file:
    txt = file.read()

print(count_distance(txt))

#____________________________________________________
#________________ PART 2 ____________________________
#____________________________________________________

with open ("day2.txt", "r") as file:
    new_txt = ''
    for text in file.read().splitlines():
        t2 = text
        for letter in 'rvbgyo':
            while letter in t2:
                new_txt += letter
                t2 = t2.replace(letter, "", 1)
    print(count_distance(new_txt))