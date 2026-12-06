from itertools import combinations

def file_opener(file="day3/data.txt"): # creates list
    with open(file, "r") as f:
        data=f.read()
    return data.splitlines()

def get_list(whole):
    counter = []
    for i in whole:
        lista=list(i)
        inside_list=[]
        for pos,char in enumerate(lista):
            if char == "#":
                inside_list.append(pos)
        if len(inside_list)!=0:
            counter.append(inside_list)
    return counter

def get_one_list(whole):
    counter = []
    for row_index, i in enumerate(whole):
        lista=list(i)
        inside_list=[]
        for pos,char in enumerate(lista):
            if char == "#":
                inside_list.append(pos)
        if len(inside_list)!=0:
            counter.append((row_index, inside_list))

    row_pairs = []
    for i in counter:
        row_index, columns = i
        row_pairs.append((row_index, list(combinations(columns, 2))))
    return row_pairs


def del_unwanted(list_data):
    for i in list_data.copy():
        if i[0]==i[1]:
            list_data.remove(i)
    print(list_data)




whole = file_opener()
counted = get_list(whole)
print(counted)
#if_hash(whole)
#print(whole)



