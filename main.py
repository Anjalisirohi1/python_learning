class Atm:
  __counter = 1
  def __init__(self):
    self.pin = ''
    self.__balance = 0
    self.cid = Atm.__counter
    Atm.__counter += 1
    # self.menu()
      
   #utility functions
  @staticmethod
  def get_counter():
      return Atm.__counter

  def get_balance(self):
      return self.__balance

  def set_balance(self,new_value):
      if type(new_value) == int:
        self.__balance = new_value
      else:
          print("Something is wrong.")


  def __menu(self):
    user_input = input("""
    Hi how can i help you?
    1. Press 1 to create pin
    2. Press 2 to change pin
    3. Press 3 to check balance
    4. Press 4 to withdraw
    5. Press anything to exit
   """)

    if user_input == '1':
      #create pin
      self.create_pin()
    elif user_input == '2':
      #change pin
      self.change_pin()
    elif user_input == '3':
      #check balance
      self.check_balance()
      self.__menu()
    elif user_input == '4':
      #withdraw
      self.withdraw()
    else:
      exit()

  def create_pin(self):
    user_pin = input("Enter your pin: ")
    self.pin = user_pin

    user_balance = int(input("Enter balance: "))
    self.__balance = user_balance

    print("Pin created successfully!")
    # self.menu()

  def change_pin(self):
    old_pin = input("Enter old pin: ")

    if old_pin == self.pin:
      #let him change pin
      new_pin = input("Enter new pin: ")
      self.pin = new_pin
      print("Pin changed successfully!")
      self.__menu()

    else:
      print("Enter valid pin!")
      self.__menu()
  def check_balance(self):
    user_pin = input("Enter your pin:")
    if user_pin == self.pin:
      print("Your balance is:",self.__balance)

    else:
      print("Invalid pin!")

  def withdraw(self):
    user_pin = input("Enter the pin: ")
    if user_pin == self.pin:
      #allow to withdraw
      amount = int(input("Enter the amount: "))
      if amount <= self.__balance:
        self.__balance = self.__balance - amount
        print("Withdrawl successful!\nRemaining balance is:",self.__balance)

      else:
        print("Insufficient balance!")
        self.__menu()

    else:
      print("Enter the correct pin!")
    # self.menu()



Atm.counter = 'hehehe'
c1 = Atm()
c2 = Atm()
c3 = Atm()

print(c1.cid)
print(c2.cid)
print(c3.cid)
print(Atm.get_counter())

print(Atm.counter)



# obj1 = Atm()
# # obj1.create_pin()
# print(obj1.get_balance())
#
# obj1.set_balance('hehehe')

# obj1.balance = "hehehe"
# print(obj1.withdraw())
#
# obj1._Atm__balance = "hehehe"
# print(id(obj1))
# obj2 = Atm()
# print(id(obj2))


