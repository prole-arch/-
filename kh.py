
from logging import exception
class User():
    def __init__(self,name: str, age: int, login, password,contacts: dict[str | None, str]):
        self.login=login
        self.name = name
        self.contacts = contacts
        self.age=age
        self.password=password

class NotificationService(User):
    def __init__(self,list_users : list[User]):
        self.list_users=self.id(list_users)
    def id(self,list_users):
        res=[]
        for i,n in enumerate(list_users):
            res.append([list_users,i])
        list_users+=res
        print(123)

    def send(self, user_contact: str, message: str, channel: str):
        if channel == "email":
            print(f"Отправка Email на {user_contact}: {message}")
        elif channel == "sms":
            print(f"Отправка SMS на {user_contact}: {message}")
        else:
            raise ValueError("Неизвестный канал")

user_1 = User(
    "name",
    13,"kollo",
    "admin123",
    {"email": "www@gnail.com", "phone_number": "+790600211"})
data = [user_1]
NotificationService(data)
class EmailNotifier(NotificationService,User):
    pass
class SMSNotifier(NotificationService):
    def sms(self):
        if len(self.contacts) < 10 and self.contacts.isdigit():
            print("вы прошли проверку")
        else:
            raise ValueError("sas")