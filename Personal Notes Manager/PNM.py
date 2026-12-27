import os

def create():
    with open(fileName, 'a') as file:
        pass

def writeNote():
    with open(fileName, 'a') as file:


        title = input('add title name:')
        content = input('add content:')
        while True:
            if title.strip() == '':
                print('dont leave title empty!')
                title = input('add title name:')
            elif content.strip() == '':
                print('dont leave content empty!')
                content = input('add content:')
            else:
                break
        file.write(title + ' : ' + content + '\n')

def viewNotes():
    with open(fileName, 'r') as file:
        mul = file.read()
    with open(fileName, 'r') as file:
        notes = file.readlines()
        if notes == []:
            print('there is no any note to view')
        else:
            return mul

def deleteNote():
    with open(fileName, 'r')as file:
        notes = file.readlines()
        if notes == []:
            print('there is no any note to delete')
            return
        title = input('add title name to delete:')
        if title.strip() == '':
            print('dont leave title empty!')
        while True:
            found = False
            for note in notes:
                part = note.split(' : ')
                if title == part[0]:
                    notes.remove(note)
                    print('the note is deleted!')
                    found = True
                    break

            if found:
                break
            else:
                print('there is no title like this in file!')
                title = input('add title name to delete:')

    with open(fileName, 'w') as file:
        for note in notes:
            file.write(note)


def searchNote():
    with open(fileName,'r')as file:
        notes = file.readlines()
        if notes == []:
            print('there is no any note to search')
            return
        found = False
        title = input('add title name to search:')
        for note in notes:
            part = note.split(' : ')
            if title == part[0]:
                print(note, end='')
                print('the note is here')
                print('-'*10)
                found = True
        if not found:
            print('the note is not here')
            print('-' * 10)


def editNote():
    with open(fileName, 'r') as file:

        notes = file.readlines()
        if notes == []:
            print('there is no any note to edit')
            return
        title = input('add title name to edit:')
        while True:
            if title.strip() == '':
                print('dont leave title empty!')
                title = input('add title name to edit:')
            else:
                break
        while True:
            found = False
            for index, note in enumerate(notes):
                part = note.split(' : ')

                if title == part[0]:
                    found = True
                    new_content = input('add new content:')
                    while True:
                        if new_content.strip() == '':
                            print('dont leave him empty!')
                            new_content = input('add new content:')
                        else:
                            break
                    part[1] = new_content
                    notes[index] = ' : '.join(part) + '\n'
                    break

            if found:
                break
            else:
                print('there is no title like this in file!')
                title = input('add title name to edit:')

    with open(fileName, 'w') as file:
        for note in notes:
            file.write(note)

def menu():
    while True:
        print('1.Write Note')
        print('2.View Notes')
        print('3.Edit Note')
        print('4.Search Note')
        print('5.Delete Note')
        print('6.Exit')

        choice = input('choose:')
        if choice == '1':
            writeNote()
        elif choice == '2':
            print(viewNotes())
        elif choice == '3':
            editNote()
        elif choice == '4':
            searchNote()
        elif choice == '5':
            deleteNote()
        elif choice == '6':
            break
        else:
            print('invalid choice')

fileName = input('add file name:')
while True:
    if fileName.strip() == '':
        fileName = input('add file name:')
    else:
        break
fileName = fileName.strip()
while True:
    if not os.path.exists(fileName):
        print('new file created!')
        create()
        break
    else:
        break

menu()









