tasks = ['gym']

def viewTasks():
    return tasks

def addTask():
    task = input('enter task name:')
    while task.strip() == '':
        task = input('pls enter task name:')
    tasks.append(task)
    return tasks

def deleteTask():
    delTask = input('enter task name:').strip()
    while delTask not in tasks:
        delTask = input('pls enter task name:')
    tasks.remove(delTask)
    return tasks

def menu():
    while True:
        print('1.add Task')
        print('2.view Tasks')
        print('3.Delete Task')
        print('4.Exit')
        userIn = input('choose:')
        if userIn == '1':
            print(addTask())
        elif userIn == '2':
            print(viewTasks())
        elif userIn == '3' and tasks == []:
            print('there is no anything to delete')
        elif userIn == '3':
            print(deleteTask())
        elif userIn == '4':
            print('GoodBye!')
            break
        else:
            print('Invalid choice')

print(menu())


