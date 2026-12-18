import os
import requests
from rich import print
os.system("clear")
count = 0
max_count = 5
password = "09889"
while count < max_count:
      code = input("Enter you password: ")
      if code == password:
         while True:
            print("1.sub domans")
            print("2.usernems")
            print("3.exit")
            choice = input("choice: ")
            if choice == "1":
               re = input("Enter you url: ")
               my_list = [
                   "/robots.txt", "/admin", "/login", "/config.php", "/secrets.json"
                  ]
               headers = {
                  "User-agint": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Mobile Safari/537.36"
    
               }            
            
               for my_ in my_list:
                   url = re + my_
                   r = requests.get(url, headers=headers, timeout=5)
                   if r.status_code == 200:
                      print(f"Found domain --> {url}")
                   elif r.status_code == 404:
                        print(f"domain Not Found --> {url}")
            elif choice == "2":
                 username = input("Enter you username: ")
                 urls = [
                    f"https://www.instagram.com/@{username}",
                    f"https://www.tiktok.com/@{username}",
                    f"https://www.youtube.com/@{username}"
                    
                 ]   
                 headers = {
                    "User-agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Mobile Safari/537.36"
                 }
                 for url in urls:
                     r = requests.get(url, headers=headers, timeout=5)                    
                     if r.status_code == 200:
                        print(f"[yellow]Found username --> {url} [/]")
                     elif r.status_code == 404:
                          print(f"[red]username Not Found --> {url} [/]")
            elif choice == "3":
                 break
         break        
                  
  
      else:
           count += 1
           print("Password error number of attempts:", count, "-->", max_count)               
if count == max_count and code != password:
   print("You have tried the password too many times; please wait 3 seconds and then try again")
                  

      
