all_data=[]
all_rdata=[]
with open("file.txt", "a") as f:
    data = input("Write something to the file:")

    cleantext = data.strip()
    all_data.append(cleantext)
    f.write(cleantext + "\n")

print(all_data)
all_rdata = all_data.copy()
with open("file2.txt", "a") as r:
    for item in all_rdata:
        r.write(item + "\n")

with open("file2.txt", "r") as j:
    for line in j:
        print(line.strip())
        



