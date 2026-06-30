#ধাপ ১.১: ভেরিয়েবল এবং ডেটা টাইপ (Variables & Data Types)
import utils.session
user_name = "Sakil"
age = 25
height = 5.8
is_developer = True

#=========================
api_name = "My First API"
version = 1.0
is_active = True

print ("API Name:",api_name)
print ("Version is:",version)
print ("Is Active:",is_active)

#ধাপ ১.২: কন্ডিশন বা শর্ত (if-else)

is_logged_in = True
 
if is_logged_in == True:
    print("API is running")
else:
    print("API is stopped")

#=========================
is_actice = True 

if is_active:
    print("API is running")
else:
    print("API is stopped")

#++++++++++++============+++++++++++
api_version = 2.0

if api_version == 2.0:
    print("This is the latest API")
else:
    print("Please update your API")

#ধাপ ১.৫: Elif (Else-If)
status_code = 404

if status_code == 200:
    print("Success")
elif status_code == 400:
    print("Not Found")
else:
    print("Error")

#==============================
api_status = 500

if api_status == 200:
    print("Data fetched successfully")
elif api_status == 404:
    print("API endpoint not found")
elif api_status == 500:
    print("Internal server error")
else:
    print("Something went wrong")

#ধাপ ১.৩: লুপ (Loops - একই কাজ বারবার করা)

for i in range(5):
    print(f"{i} Hello Python")
   # print(i)

#=================================
for i in range(5):
    print("Fetching API data...")

# ধাপ ১.৪: While লুপ (While Loop)
count = 1
while count <= 3:
    print(f"Loading ....{count}")
   # count = count + 1
    count += 1
#=================================

loading_percent = 0
while loading_percent <=100:
    print(f"Loading API:{loading_percent} %")
    loading_percent += 20
"""
#ধাপ ১.৬: ইউজারের কাছ থেকে ইনপুট নেওয়া (Input)

# সাধারণ স্ট্রিং (String) ইনপুট নেওয়া
user_name = input("Enter your name: ")
# ইন্টিজার (Integer) ইনপুট নেওয়া (int দিয়ে কনভার্ট করা হয়েছে)
user_age = int(input("Enter your age: "))

print(f"User is {user_name} and age is {user_age}")

#================================
project_name = input("Enter project name: ")
total_apis = int(input("How many APIs?"))

print(f"Project {project_name} will have {total_apis} APIs")
"""
#ধাপ ২.১: লিস্ট (List)
frameworks = ["Flutter","Django","FastAPI"]

print(frameworks)

print(frameworks[0])

#============================
api_methods =["GET","POST","PUT","DELETE"]

print(api_methods)

print(api_methods[1])

#ধাপ ২.২: ডিকশনারি (Dictionary) - API-এর প্রাণ!
user_info = {
    "id":101,
    "name":"Sakil",
    "role":"Flutter Developer"
}

print(user_info)
print(user_info["name"])

#================================

api_response = {
    "status":200,
    "message":"Success",
    "data":"User logged in"
}
print(api_response)
print(api_response["message"])

#ধাপ ৩.১: ফাংশন (Functions)

def greet_user(name):
    print(f"Hello {name}")

greet_user("Sakil")

#==============================

def get_full_url(endpoint):
 base_url = "https://api.myproject.com/"
 return f"{base_url}{endpoint}"

user_url = get_full_url("users")
print(user_url)

#ধাপ ৩.২: ক্লাস এবং অবজেক্ট (Class & Object)

class APIResponse:
# এটি হলো কনস্ট্রাক্টর
    def __init__(self,status,data):
        self.status = status
        self.data = data
# অবজেক্ট তৈরি (new কিওয়ার্ড লাগে না)
response = APIResponse(200,"Success")
print(response.status)
print(response.data)

#================================
class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

product1 = Product("Laptop",12000)
print(product1.name)
print(product1.price)  

#Inheritance (ইনহেরিটেন্স)

class Person:
    def __init__(self,name):
        self.name = name

    def speak(self):
            print(f"{self.name} is speaking")
# Developer ক্লাসটি Person ক্লাসকে ইনহেরিট করল
class Developer(Person):
    def write_code(self):
        print(f"{self.name} is writing code in Python")
# Developer এর অবজেক্ট বানালেও সে Person এর speak() ফাংশন ব্যবহার করতে পারবে
dev1 = Developer("Sakil")
dev1.speak()
dev1.write_code()        
#=====================================
class AppUser:
    def __init__(self,name,email):
        self.name = name
        self.email = email
    def login(self):
        print(f"{self.name} has logged in.")
class Admin(AppUser):
    def delete_user(self):
        print(f"Admin {self.name} deleted a user.")        
admin1 = Admin("Sakil","sakil@gmail.com")
admin1.login()
admin1.delete_user()
      
#Method Overriding এবং super() ফাংশন
class Animal:
    def __init__(self,name):
        self.name = name
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)# প্যারেন্ট ক্লাসের __init__ কে কল করা হলো
        self.breed = breed  # চাইল্ড ক্লাসের নিজস্ব ভেরিয়েবল      
dog1 = Dog("Buddy","Bulldog")
print(dog1.name)
#(লক্ষ্য করুন: super().__init__() এর ভেতরে self লিখতে হয় না!)
#========================================
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
class Manager(Employee): 
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department = department
manager1 = Manager("Sakil",500000,"CSE") 
print(f"Name is {manager1.name} and Salary is {manager1.salary} and Department is {manager1.department}")              

#প্রাইভেট ভেরিয়েবল (Private Variables)

class BankAccount:
    def __init__(self,balance):
        self.__balance = balance # এটি এখন প্রাইভেট ভেরিয়েবল

    def show_balance(self):
        # ক্লাসের ভেতরের ফাংশন প্রাইভেট ভেরিয়েবল ব্যবহার করতে পারে
        print(f"Your balance is {self.__balance}")

account1 = BankAccount(50000)
account1.show_balance()

#====================================

class UserAccount:
    def __init__(self,username,password):
        self.username = username
        self.__password = password
    def check_password(self,input_pass):
        if input_pass == self.__password:
            print("Access Granted")
        else:
            print("Access Denied")
user1 = UserAccount("Sakil","secret123")
user1.check_password("secret123")

#Pydantic দিয়ে API-এর মডেল তৈরি
from pydantic import BaseModel # type: ignore

# BaseModel কে ইনহেরিট করে আমাদের নিজস্ব মডেল তৈরি
class UserData(BaseModel):
    username: str  # এখানে টাইপ বলে দিতে হয়
    age: int

# অবজেক্ট তৈরি
user1 = UserData(username="Sakil", age=25)
print(user1)

 






