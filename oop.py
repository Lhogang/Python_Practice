class Student:
   
   college_name ="Padmashree college"
   
   def __init__(self, name , marks):
      self.name = name
      self.marks = marks
      
   def get_avg(self):
        sum = 0
        for val in self.marks:
            sum = sum +  val
            avg = sum/3
        print(self.name, avg)
        
        
        
      
      
s1 = Student ("Lhosang", [67,83,73])
s1.get_avg()
