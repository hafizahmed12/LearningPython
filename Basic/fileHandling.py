import os
with open("file.txt","a") as f:
    f.write("I am muhammad ahmad. ")
with open("file.txt", "r") as f:
    print(f.read())
print(os.path.getsize("file.txt"))