# class Person:
#
#   def __init__(self,name_input,country_input):
#     self.name = name_input
#     self.country = country_input
#
#   def greet(self):
#     if self.country == 'india':
#       print('Namaste',self.name)
#     else:
#       print('Hello',self.name)
#
# p = Person("Anjali","india")
# p.greet()
# print(p.country)
# print(p.name)
#
# p.gender = "Female"
# print(p.gender)






class Person:
    def __init__(self,name,gender):
        self.name = name
        self.gender = gender

# def greet(person):
#     print(id(person))
#     person.name = "Radhika"
#     print(person.name)
    # print("Hi my name is",person.name,"I am a",person.gender)
    # p1 = Person("Radhika","Female")
    # return p1

p1 = Person("Anjali","Female")
p2 = Person("Radhika","Female")
p3 = Person("Anushka","Female")
L = [p1,p2,p3]
d = {'p1': p1,'p2' : p2,'p3' : p3}
# print(L)
# greet(p1)
# print(p1.name)
for i in L:
    print(i.name,i.gender)
for i in d:
    print(d[i].name,d[i].gender)
