import os
import shutil


# current directory
current=os.getcwd()
print(current)

# create folder
os.mkdir("example")
os.mkdir("example1")

# list of folders
os.listdir()

# change directory
os.chdir("example")
#to check current directory 
print(os.getcwd())

with open("test.txt","w") as file:
      file.write("Artificial intelligence (AI) mimics human intelligence using smart computer systems. It allows machines to learn from data, solve problems, and adapt without being manually reprogrammed for every step.")

#  copy file
shutil.copy("test.txt","copy.txt")

# move file
shutil.move("test.txt","move.txt")

# delete a file
os.remove("move.txt")


# move to prrevious directory 
os.chdir("..")

#delete directory
os.rmdir("example1")
