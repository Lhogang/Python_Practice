class Student:
    
    def __init__(self, name, marks):
        
        self.name = name
        self.marks = marks
    
    def get_avg(self):
        
        sum = 0
        for val in self.marks:
            sum += val
            average = sum/3
        print(self.name,"average marks is: ", average)
        
        

s1 = Student("lhosang", [50, 40, 60])
s1.get_avg()
        
    