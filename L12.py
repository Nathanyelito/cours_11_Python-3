import csv
try:
    f = open("names.txt","r+")
    for l in f.readlines():
        print(l)
except FileNotFoundError:
    print("There is no file with this name")

def open_file():
    found = False
    while not found:
        rep = input("Could you give me the name of your file : ")
        try:
            f = open(rep,"r+")
            for l in f:
                    print(l)
            found = True
        except FileNotFoundError:
            print("There is no file with this name")
#open_file()

def read_csv():
    f = open("deniro.csv")
    reader = csv.reader(f)
    print(reader)
    for l in reader:
        print(l)
#read_csv()

def minMaxAvg():
    max = -1000
    title_max = ""
    min = 1000
    title_min = ""
    totale = 0
    count = 0
    f = open("deniro.csv")
    reader = csv.reader(f)
    next(reader)
    for l in reader:
        totale+=int(l[1])
        count+=1
        if min > int(l[1]):
            title_min = l[2]
            min = int(l[1])
        if max > int(l[1]):
            title_max = l[2]
            max = int(l[1])
    print(f"Mon totale est {totale} et Mon count est {count}")
    print(f'Mon avg est {totale/count} ')
    print(f"Mon max Score est {max} et le title du film est {title_max}")
    print(f"Mon max Score est {min} et le title du film est {title_min}")

minMaxAvg()

def register():
    file1 = open("ages.txt","r+")
    file2 = open("ages.txt","r+")
    ages = []
    names = []
    for line in file1:
        ages.append(line.strip())
    for line in file1:
        names.append(line.strip())
    print(names)
    print(ages)
    dic = dict(zip(names,ages))
    print(dic)
register()
                     