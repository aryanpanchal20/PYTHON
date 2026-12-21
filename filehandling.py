try:
    f=open("Demo.txt","x")
    print(f,"file created")
except:
    print("File already exist")

# f=open("Demo.txt","w")
# f.write("HELLO FILE")
# f=open("Demo.txt","a")
# f.write("\nHI I AM ARYAN")
# print("data added")

# f=open("Demo.txt","r")
# print(f.read())
# print(f.readline())
# print(f.readlines())

with open("DEmo.txt",'r') as f:
    print(f.readlines())

#print(f.read()) --will throw error

