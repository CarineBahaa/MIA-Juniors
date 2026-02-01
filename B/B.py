import re
f = open(r"C:\Users\Bahaa\MIA-Juniors\B\input.txt")
y = f.readlines()
valid_games = []

for line in y:
    t = re.split(r'[:,;\s]+',line)
    b = 0
    r = 0
    g = 0
    blue_count = []
    red_count = []
    green_count = []
    for i in range(2,len(t)):
        if t[i] == 'blue':
            blue_count.append(int(t[i-1]))
        elif t[i] == 'red':
            red_count.append(int(t[i-1]))
        elif t[i] == 'green':
            green_count.append(int(t[i-1]))
        else:
            continue
    b = sum(blue_count)
    r = sum(red_count)
    g = sum(green_count)
    if b>14 or r>12 or g>13:
        continue
    else:
        valid_games.append(int(t[1]))
        continue

print(sum(valid_games))
f.close()