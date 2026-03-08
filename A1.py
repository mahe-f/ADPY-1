file= open('demo.txt','r')
print("File in Read Mode -")
print(file.read())

file.close()

file2 = open('demo.txt', 'w')
file2.write(" File in write mode....")
file2.write("Hi! I am Mahe, I am computer engineer. ")

file2.close()

file3= open('demo.txt', 'a')
file3.write("\n File in append mode....")
file3.write("Hi! I am ASH. I am 10 year old")

file3.close()