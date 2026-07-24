class student():
    semester="2"
    college="SRMCEM"
    attendance="85"
    
    def getinfo(self):
        print("name",self.name)
        print("college",self.college)
        print("attendance",self.attendance)
    
class faculty():
    salary="50000"
    year_of_joining="2008"
    age="54"
    
    def getinfo(self):
        print("name",self.name)
        print("salary",self.salary)
        print("age",self.age)
    
class authority():
    salary="100000"
    position="HoD"
    age="76"
    
    def getinfo(self):
        print("name",self.name)
        print("salary",self.salary)
        print("age",self.age)
        print("position",self.position)
        
Kritika=student()
Shatish_Chandra=authority()
DK_Mishra=faculty()
Kritika.name="Kriitika"
Shatish_Chandra.name="Shatish Chandra"
DK_Mishra.name="D.K Mishra"

Kritika.getinfo()
Shatish_Chandra.getinfo()
DK_Mishra.getinfo()

 

    
    