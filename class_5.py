# Write a class Train which has methods to book a ticket, get status, and get the fare information.

import random

class Train:

    trainNo = random.randint(10000,100000)
    trainFare = random.randint(500,700)

    def bookTicket(self, From, To):
        print(f"Hello, passenger! Your ticket is booked in train : {self.trainNo}\nFrom {From} to {To}.")

    def getStatus(self):
       print(f"Train {self.trainNo} is running on time.")

    def getFare(self):
        print(f"Ticket fare is {self.trainFare} for train : {self.trainNo}")       

t1 = Train()

t1.getFare()
t1.bookTicket("Ahmedabad","Jetpur")        
t1.getStatus()

