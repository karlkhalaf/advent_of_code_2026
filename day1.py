#____________________________________________________
#________________ PART 1 ____________________________
#____________________________________________________

res = {}
m = 1

with open ("day1.txt", "r") as file:
    data = file.read().splitlines()
    for line in data:
        if line in res:
            res[line] += 1
        else:
            res[line] = 1
    for i in range(3):
        max_key = max(res, key=res.get)
        m *= int(max_key)
        del res[max_key]

print(m)

#____________________________________________________
#________________ PART 2 ____________________________
#____________________________________________________

res = {}
m = 1

with open ("day1.txt", "r") as file:
    data = file.read().splitlines()
    for line in data:
        if line in res:
            res[line] += 1
        else:
            res[line] = 1
    for i in range(3):
        min_key = min(res, key=res.get)
        m *= int(min_key)
        del res[min_key]

print(m)