import os

path = "/"

# content= os.listdir(path)
# cwd= os.getcwd()
# system= os.name
# print(cwd)
# print(content)
# print(system)



    

creating_file= "/good"

def checkCreated_Folder():
    print("folder details :")
    details= os.listdir(path)
    print(details)
if os.path.exists(creating_file):
    print("Folder is already exists")
    checkCreated_Folder()
else:
    os.mkdir(creating_file)
    print("Folder created successfully")
    checkCreated_Folder()
    
