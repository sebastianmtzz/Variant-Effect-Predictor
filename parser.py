with open('example.vcf', 'r') as file: #with makes it so you dont have to worry about closing file, it does it for you
    data = file.read()
    
newList = []
def count(data):
    for x in data:
        if x[0] != '#':
            newList.append(x)
    

print(newList)
