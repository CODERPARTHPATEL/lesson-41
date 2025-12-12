class person( object ):
    def __int__(self, name, idnumber):
                    self.name = name
                    self.idnumber = idnumber
    def display(self):
                       print(self.name)
                       print(self.idnumber)
class employee ( person ):
    def __init__ (self, name, idnumber,salary,post):
            self.salary = salary
            self.post = post

            person.__init__(name, idnumber)

 #shows sallary idnumber role name and salary
a = employee('penguin', 20252026,15000,'doctor')

#makes the function show
a.display()