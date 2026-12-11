# class Dog:

#     def __init__(self, name, breed, owner):
#         self.name = name
#         self.breed = breed
#         self.owner = owner

#     def bark(self):
#         print("woof woof")

# class Owner:
#     def __init__(self, name, address, number):
#         self.name = name
#         self.address = address
#         self.phone_number = number


# owner1 = Owner("Danny", "Old woods", "1326-4568")
# dog1 = Dog("Bolt", "Retriver",owner1)
# # dog1.bark()
# print(dog1.owner.name)


# owner2 = Owner("Laurel", "Old woods", "1326-4568")
# dog2 = Dog("Freya","Greyhound",owner2)
# # dog2.bark()
# print(dog2.owner.name)

# Encapsulation
class BankAccount:
    def __init__(self):
        self._balance = 0.0

    @property
    def balance(self):
        return self._balance

    def deposit(self,amount):
        if amount<=0:
            raise ValueError("amount shuld be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount<=0:
                raise ValueError("amount shuld be positive")
        if amount > self._balance:
            raise ValueError("insufficient balance")
        self._balance -= amount
        


account = BankAccount()
print(account.balance)
account.deposit(1.99)
print(account.balance)
account.withdraw(0.99)
print(account.balance)
account.withdraw(100)
