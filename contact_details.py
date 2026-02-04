contact = {}

while True:
    print("1: contact Name: ")
    print("2: view all contact")
    print("3: search a contact")
    print("4: Exit ")
    
    choice = input("Enter what you wanna do: ")
    
    if choice == "1":
        
        name = input("ENter the contact Name: ")
        
        number = input("Enter the contact number: ")
        if len(number) == 10 and number.isdigit():
            contact[name]= number
            print("COntacat added succesfully: ")
        else:
            print("use 10 digit")
    
    elif choice =="2":
        if not contact:
            print("no contact found")
        else:
            print ("contact list")
            for contact_name, contact_number in contact.items():
                print(name , ":" ,number)
                
    elif choice == "3":
        search_name = input("ENter the name you want to search: ")
        if search_name in contact:
            print("found: ", search_name , "and " ,contact[search_name])
        else: 
            print("contact not found")
            
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("envalid choice")
    
    
    