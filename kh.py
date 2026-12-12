class User:
    def __init__(self,login: str,password: str,name: str = "Без имени",age: int = 0,contacts: dict=None):
        self.login = login
        self.password = password
        self.name = name
        self.age = age
        self.contacts =contacts{"email": "ira@email.com","Number": "+7905939552",}
class NotificationService(User):
    def __int__(self,d:list(User.name) ):
        self.d=d
    def id(self.d):
        for i in list(User.name):
            id+=1
        return f"id:  {id} login : {self.login}"
    def sms():
        
    def send(self, user_contact: str, message: str, channel: str):
        if channel == "email":
            print(f"Отправка Email на {user_contact}: {message}")
        elif channel == "sms":
            print(f"Отправка SMS на {user_contact}: {message}")
        else:
            raise ValueError("Неизвестный канал")
class SMSNotifier(NotificationService,user):
     if self.contacts["Number"].isdigit() and len(self.contacts)>10:
         raise ValueError
