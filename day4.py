#____________________________________________________
#________________ PART 1 ____________________________
#____________________________________________________

def min_instructions(barcode):
    for k in range(1, len(barcode) + 1):
        slots = {}
        valid = True
        for i, color in enumerate(barcode):
            if color == '?':
                continue
            r = i % k
            if r in slots and slots[r] != color:
                valid = False
                break
            slots[r] = color
        if valid:
            return k


with open("day4.txt", "r") as file:
    lines = file.read().splitlines()
    total = sum(min_instructions(line) for line in lines)

print(total)

#____________________________________________________
#________________ PART 2 ____________________________
#____________________________________________________

def min_instructions(barcode):
    known = [(i, c) for i, c in enumerate(barcode) if c != '?']
    for k in range(1, len(barcode) + 1):
        slots = {}
        valid = True
        for i, color in known:
            r = i % k
            if r in slots and slots[r] != color:
                valid = False
                break
            slots[r] = color
        if valid:
            return k


with open("day4.txt", "r") as file:
    barcode = "".join(file.read().splitlines())

print(min_instructions(barcode))