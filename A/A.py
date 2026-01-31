x = input("Enter your lines: ")
dict = {
    'one' : 1,
    'two' : 2,
    'three' : 3,
    'four' : 4,
    'five' : 5,
    'six' : 6,
    'seven' : 7,
    'eight' : 8,
    'nine' : 9,
}
for i in range(1,len(x)+1):
    t = x.replace("one", "1")
    t = x.replace("two", "2")
    t = x.replace("three", "3")
    t = x.replace("four", "4")
    t = x.replace("five", "5")
    t = x.replace("six", "6")
    t = x.replace("seven", "7")
    t = x.replace("eight", "8")
    t = x.replace("nine", "9")
print(t)