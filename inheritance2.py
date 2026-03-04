class Phone:
    def __init__(self, price, brand, camera):
        print ("Inside phone constructor")
        self.__price = price
        self.brand = brand
        self.camera = camera

    # def buy(self):
    #     print("Buying a phone")


class Smartphone(Phone):
     def __init__(self,price,brand,camera,os,ram):
         print("Inside SmartPhone constructor")
         super().__init__(price,brand,camera)
         self.os = os
         self.ram = ram
         print("Inside SmartPhone constructor")

s = Smartphone(20000,'Samsung',13,'Android',8)

print(s.os)
print(s.brand)

