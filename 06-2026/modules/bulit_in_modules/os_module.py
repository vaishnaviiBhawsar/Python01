'''The os module is a built-in Python module used to interact with the Operating System. 
It helps you work with files, folders, directories, environment variables, and system information.

---------------------------------------------------
| Function           | Purpose                    |
| ------------------ | -------------------------- |
| `os.getcwd()`      | Current directory          |
| `os.chdir()`       | Change directory           |
| `os.listdir()`     | List files/folders         |
| `os.mkdir()`       | Create one folder          |
| `os.makedirs()`    | Create nested folders      |
| `os.rmdir()`       | Remove empty folder        |
| `os.remove()`      | Delete a file              |
| `os.rename()`      | Rename a file/folder       |
| `os.path.exists()` | Check if path exists       |
| `os.path.isfile()` | Check if it is a file      |
| `os.path.isdir()`  | Check if it is a directory |
| `os.name`          | Operating system name      |
---------------------------------------------------
'''


import os 
cwd = os.getcwd()   #cwd=current work directory
print("current directory",cwd)

#creating new folder in current dir
'''
import os
os.mkdir("vaish")
print("done") '''


#Shows all files and folders in a directory.
'''import os 
print(os.listdir("."))'''

'''#remove folder
import os
os.rmdir("vaish")'''

'''import os
os.mkdir("user_defined_modules")
print("done")
'''
#current processing id
'''import os
print(os.getpid())'''


'''

print(os.getcwd())
os.chdir("..")   # Parent folder me jao
print(os.getcwd())

os.chdir("class_work")
print(os.getcwd())'''

#os.makedirs()
#Creates multiple nested folders.
'''os.makedirs("A/B/C")
'''
#7. os.remove() -->Deletes a file.


print(os.path.isfile("time_module.py"))
print(os.path.isfile("datetime_module.py"))
print(os.path.isfile("user_defined_modules"))

print(os.path.isdir("datetime_module.py"))

print(os.name)