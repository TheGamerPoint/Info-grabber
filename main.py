# https://github.com/TheGamerPoint/Info-grabber
# If you have any bugs you want to report DM thegamerpoint on discord user id: 1076614414276493362

# Don't edit below this line unless you know what your doing
import requests, os

info = requests.get("https://ipinfo.io/json").json() # Grabs your ip

print(info["ip"]) # Prints your ip
print(info["city"]) # Prints your city
print(info["region"]) # Prints your region
print(info["country"]) # Prints your country
os.system('pause') # Stops the console from closing
