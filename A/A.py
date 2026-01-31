f = open(r"C:\Users\Bahaa\MIA-Juniors\A\input.txt")
x = f.readlines()

dict = {
    "one" : "1",
    "two" : "2",
    "three" : "3",
    "four" : "4",
    "five" : "5",
    "six" : "6",
    "seven" : "7",
    "eight" : "8",
    "nine" : "9",
}
nums = []
t = None
for line in x:
    digits = []
    for i in range(len(line)):
        if line[i].isdigit():
            digits.append(line[i])
        for word, value in dict.items():
            if line.startswith(word, i):
                digits.append(value)
    t = digits[0]+digits[-1]
    nums.append(int(t))
final_num = sum(nums)
print(final_num)
    
f.close()