import random
import pystyle
import sys
import webbrowser
import os
import requests 
import time
import colorama
from colorama import Fore     

while True:
    print("""


    ▄████  ██       ▄     ▄▄▄▄▀ ████▄ ████▄ █     
    █▀   ▀ █ █  ▀▄   █ ▀▀▀ █    █   █ █   █ █     
    █▀▀    █▄▄█   █ ▀      █    █   █ █   █ █     
   █      █  █  ▄ █      █     ▀████ ▀████ ███▄  
    █        █ █   ▀▄   ▀                      ▀ 
     ▀      █   ▀                                
        ▀                                                                     
                                                                                              
          

                               

           made by voxxy   https://discord.gg/hWt2PJehTT                                         
                        v1.0
""")

    print("------OSINT----------------------DISCORD--------------ATTACKS--------")
    print(f"{'1 OSINTFRAMEWORK':<20}{'4 COMING SOON'}              {'7 SMS BOMB'}")
    print(f"{'2 OPEN DB':<20}{'5 JOIN MY DISCORD'}")
    print(f"{'3 IP LOOKUP':<20}{'6 coming soon'}")                         

    choice = input("pick a choice 1-7 (or q to quit): ")

    if choice == "1":
        webbrowser.open('https://osintframework.com/')

    elif choice == "2":
        webbrowser.open('https://doxbin.com/')

    elif choice == "3":
        print("IP LOOKUP")
        ip = input("Enter IP address: ").strip()
        if not ip:
            ip = "me"

        try:
            data = requests.get(f"http://ip-api.com/json/{ip}").json()
            print("\n--- IP Lookup Result ---")
            print("IP      :", data.get("query"))
            print("Country :", data.get("country"))
            print("City    :", data.get("city"))
            print("Region  :", data.get("regionName"))
            print("ISP     :", data.get("isp"))
        except:
            print(Fore.RED + "error")

    elif choice == "5":
        webbrowser.open("https://discord.gg/hWt2PJehTT")

    elif choice == "7":
        webbrowser.open('https://mytoolstown.com/smsbomber/')

    elif choice.lower() == "q":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")

    input("\nPress Enter to return to menu...")
    os.system('cls' if os.name == 'nt' else 'clear')