from abc import ABC,abstractmethod

class BankApp(ABC):


    def database(self):
        print("Connected to data base.")

    @abstractmethod
    def security(self):
        pass
    @abstractmethod
    def display(self):
        pass

class MobileApp(BankApp):
    def mobile_login(selfs):
        print("Login into mobile!")

    def security(self):
        print("Mobile Security")

    def display(self):
        print("Display!")

mob = MobileApp()






