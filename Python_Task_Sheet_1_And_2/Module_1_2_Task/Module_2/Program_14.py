# 14. Abstract Base Class
# Create an abstract Notification class with send(). Implement EmailNotification, SMSNotification, and
# PushNotification.

from abc import ABC,abstractmethod

class Notification(ABC):
    
    @abstractmethod
    def send(self): pass


class EmailNotification(Notification):
    def send(self):
        print("Send Notification Via Email:")


class SMSNotification(Notification):
    def send(self):
        print("Send Notification Via SMS :")




E1=EmailNotification()
SMS1=SMSNotification()

E1.send()
SMS1.send()


# N1=Notification()
# N1.send()