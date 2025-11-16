#Read---->opens the file for reading

# f=open("ap10-11task.py","r")
# print(f.read())
# print(f.read(10))
# print(f.read(20))
# print(f.readline())
# print(f.readlines())
# print(type(f.read()))
# print(f.tell())
# print(f.seek(0))


# f=open("C:/Users/kalai/Desktop/Python-Codes/ap10-11task.py","r")         #absolute path
# f=open(r"C:\Users\kalai\Desktop\Python-Codes\ap10-11task.py","r")
# print(f.read(10))
# print(f.read(20))
# print(f.readline())
# print(f.readlines())
# print(type(f.read()))
# print(f.tell())
# print(f.seek(0))


#Write--->opens the file for writing

# f=open(r"C:\Users\kalai\Desktop\Python-Codes\ap10-11task.py","w")
# lines1=["Aaliyaa\n","Arfa\n"]
# print(f.write("Nainaa"))
# print(f.write("Parveen"))
# print(f.writelines(lines1))


#Append

# f=open(r"C:\Users\kalai\Desktop\Python-Codes\ap10-11task.py","a")
# f=open(r"C:\Users\kalai\Desktop\Python-Codes\ap10-11task.py","r")
# print(f.read(10))
# print(f.write("Parveen"))

# f=open("myfile.py","rb")
# print(f.read())

#os methods

import os
# print(os.name)

# print(os.getlogin())

# print(os.cpu_count())

# os.system("python --version")

# os.system("python apday1.py")

# os.system("mysql --version")

# a="apday1.py"
# b="apday2.py"
# path=os.path.join("apday1.py","apday2.py")
# print(path)

# a="apday1.py"
# print(os.path.exists(a))


# a="apda1.py"
# print(os.path.exists(a))

# a="apday1.py"
# print(os.path.isfile(a))

# a="C:/Users/kalai/Desktop/Python-Codes/ap10-11task.py"
# print(os.path.isfile(a))

# a="C:/Users/kalai/Desktop/Python-Codes"
# print(os.path.isfile(a))                   #Directory

# a="C:/Users/kalai/Desktop/Python-Codes"
# print(os.path.isdir(a))

# a="C:/Users/kalai/Desktop/Python-Codes/ap10-11task.py"
# print(os.path.isdir(a))

# a="C:/Users/kalai/Desktop/Python-Codes/ap10-11task.py"
# print(os.path.abspath(a))

# a="ap10-11task.py"
# print(os.path.abspath(a))

# print(os.path.isdirname("C:/Users/kalai/Desktop/Python-Codes"))

# a="C:/Users/kalai/Desktop/Python-Codes"
# print(os.path.basename(a))

# print(os.getcwd())

print(os.listdir(path="C:/Users/kalai/Desktop/Python-Codes"))

os.mkdir("myfilestext")


