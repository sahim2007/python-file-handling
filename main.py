from pathlib import Path
import os
def createfile():
    try:
        name=input('Enter your file name:')
        path=Path(name)
        if not path.exists():
            with open(path,'w') as f:
                data=input('what you want to write:')
                f.write(data)
            print('File created sucessfully')
        else:
            print('error file name already exists')
    except Exception as err:
        print(f"an error occured as {err}")
def readfile():
    try:
        name=input('Please enter your file name:')
        path=Path(name)
        if path.exists():
            with open(path,'r') as f:
                content=f.read()
            print(f"Your file content is\n{content}")
        else:
            print('Error no such file exist')
    except Exception as err:
        print(f'Error occured as {err} ')
def updatefile():
    try:
        name=input('Enter your file name:')
        path=Path(name)
        if path.exists():
            print('operations')
            print('1. Renaming the file')
            print('2. appending the content')
            print('3. Overwriting the file')

            choice=int(input('Enter your operation:'))

            if choice==1:
                newname=input('Enter your new file name:')
                new_path=Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print('renamed successfully')
                else:
                    print('file already exists')
            elif choice==2:               
                with open(path,'a') as f:
                    data=input('What you want to append:')
                    f.write(" \n"+data)
                print('Successfully appended')
            elif choice==3:
                with open(path,'w') as f:
                    data=input('What you want to overwrite:')
                    f.write(" \n"+data)
                print('Successfully overwritten')
    except Exception as err:
        print(f'an error occured as {err}')



        print(f"an error occured as {err}")
def deletefile():
    try:
        name=input('Enter the file name:')
        path=Path(name)
        if path.exists():
            path.unlink()
            print('file deleted successfully')
        else:
            print('Error no such file exists')
    except Exception as err:
        print(f'An error occured as {err}')
    
    



print('Enter 1 for creating a file')
print('Enter 2 for reading a file')
print('Enter 3 for updating a file')
print('Enter 4 for deleting a file')

option=int(input('\nEnter your response:'))

if option==1:
    createfile()
if option==2:
    readfile()
if option==3:
    updatefile()
if option==4:
    deletefile()
    