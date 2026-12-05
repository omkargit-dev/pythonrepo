from functions import (
    createtask,
    updatestatusoftask,
    listalltask,
    deletetask
)

def menu():
    while True:
        print('\n***** TO DO LIST *****')
        print('1. Create task')
        print('2. List all tasks')
        print('3. Update task status')
        print('4. Delete task')
        print('5. Exit')

        choice = input('Enter choice: ')

        if choice == '1':
            createtask()

        elif choice == '2':
            listalltask()

        elif choice == '3':
            updatestatusoftask()

        elif choice == '4':
            deletetask()

        elif choice == '5':
            print('Thank you!')
            break

        else:
            print('Invalid input!')
