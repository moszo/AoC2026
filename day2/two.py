def file_opener(file="day2/data.txt"): # creates list
    with open(file, "r") as f:
        data=f.read()
    return data.strip()

def pattern_lister(program):
    pattern=[]
    for i in program:
        pattern.append(i)
    return pattern

def find_pattern(data,pattern):
    # use split() t split data string and than count how many (-1) appearnces are there in the code
    list1 = []
    for i in range(len(pattern)):
        val = pattern[i]
        interesting, new_data = data.split(val, 1)
        list1.append(len(interesting)+1)
        data=f"{new_data}"
    num = 0
    for i in list1:
        num+=i
    print(num-1)

    
program = file_opener("day2/data.txt")
data = "roygbv" * 1000
pattern = pattern_lister(program)
find_pattern(data,pattern)

