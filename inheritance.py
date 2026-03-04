
#parent class
class User:
    def __init__(self):
        self.name = 'anjali'

    def login(self):
        print("login")

#child class
class Student(User):
    def __init__(self):
        self.rollno = 190

    def enroll(self):
        print("Enroll into the class!")



u = User()
s = Student()
print(s.name)
s.login()
s.enroll()


