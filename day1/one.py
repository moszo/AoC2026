
def file_opener(file="day1/data.txt"): # creates list
    with open(file, "r") as f:
        data=f.read()
    new = data.splitlines()
    return new


def take_unique_values(lista):
    unique = []
    for i in lista:
        if i not in unique:
            unique.append(i)
    return unique

def dictionary(uniq, lista):
    dic = {}
    for item in uniq:
        dic[item] = lista.count(item)
    desc = {
    k: v
    for k, v in sorted(dic.items(), key=lambda item: item[1], reverse=False)
}
    return desc

lista = file_opener()
unique = take_unique_values(lista)
counter = iter(dictionary(unique, lista))
value1 = int((next(counter)))
value2 = int(next((counter)))
value3 = int((next(counter)))
val = value1*value2*value3
print(val)