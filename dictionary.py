
# dict = {}

# dict ["table"] = ["a piece of furniture", "list of facts and figure"]
# dict["cat"] = "a smaall animal"
# dict = {
#     "table" : ["a piece of furniture", "list of facts and figures"],
#     "cat" : "a small animal",
# }


# print(dict)
# print(dict.keys())
# print(dict.values())
# print(dict.items())
# print(dict.get("table"))
# print(dict.update())

# starts with an empty dictionary
dict = {}
# enter the marks of 3 subject by user
marks1 = float(input("Enter the marks for python : ")) 
marks2 = float(input("Enter the marks jave : ")) 
marks3 = float(input("Enter the marks database : ")) 


# add one by one

dict["python"] = marks1
dict["java"] = marks2
dict ["database"] = marks3




# subject key as key and marks as value

print (dict)