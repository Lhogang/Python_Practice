# creating blank list to add the task of user
tasks = []

# displaying the menu what user can perform
def display_menu():
    print("1: Add the task")
    print("2: Edit task")
    print("3: Delete task")
    print("4: Exit")
    
# initializing the infinite loop to perform the action for the user

while True:
    
    choice = input("Enter the choice: ")
    
    # option 1 add task
    
    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        print("task added successfully")
        
        
    # Option 2 Edit the task
    elif choice == "2":
        if tasks:
            for i, task in enumerate(tasks):
                print(f"{i+1}.{task}")
        # make user to edit in the list by the help of index
            try:
                tasks_index = int(input("Enter the task index to edit"))  -1
                
                # checking if the entered indez is valid or not
                
                if 0 <= tasks_index < len(tasks):
                    new_task = input("Enter the new Task: ")
                    
                    tasks [tasks_index]= new_task
                    print("Task edited succesfully")
                    
                else:
                    print("Invalid Index")
            except ValueError:
                print("Please enter the valid task_index number")
        else:
            print("no task is to edit")

    # Option 3 to delete the task 
    elif choice == "3":
        
        if tasks:
            for i, task in enumerate(tasks):
                 print(f"{i +1}.{task}")
                 
            try: 
                task_index = int(input("Enter the task index: "))
                
                if 0<= tasks_index < len(tasks):
                    tasks.pop(tasks_index)
                    print("task deleted succesfully")
                else:
                    print("Invalid Index")
                    
            except ValueError:
                print("Please enter the valid task_index")
                    
        else: 
            print("no task is to edit")
        
        # Option 4 choice is to exit
        
    elif choice=="4":
        print("Exiting the application")
        break
    else:
        print("Invalid Choice")
    
    