import random
from colorama import Fore, init

init(autoreset=True)


destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why dont programmers like bugs? Too many bugs crawling around ",
    "Why did the computer go to the doctor? It caught a virus ",
    "Travellers are always warm… cause they visit hot spots "
]

climate_info = {
    "bali": "hot  humid",
    "maldives": "sunny  warm",
    "phuket": "rainy  hot",
    "swiss alps": "cold  snowy",
    "rocky mountains": "cool breezy",
    "himalayas": "freezing cold",
    "tokyo": "warm  cool",
    "paris": "chilly winters",
    "new york": "hot summers"
}

timezones = {
    "bali": "UTC+3",
    "maldives": "UTC+5",
    "phuket": "UTC+1",
    "swiss alps": "UTC+6",
    "rocky mountains": "UTC-0",
    "himalayas": "UTC+5",
    "tokyo": "UTC+2",
    "paris": "UTC+5",
    "new york": "UTC-1"
}

weather_conditions = ["sunny", "cloudy", "rainy", "stormy", "snowy"]


def greet_user():
    print(Fore.CYAN + "Hi Im TravelBot ")
    name = input(Fore.YELLOW + "whats your name? ")
    print(Fore.GREEN + f"Nice to meet u, {name}, Lets plan a trip")
    return name

def recommend():
    print(Fore.CYAN + "I can suggest beaches, mountains, or cities ")
    choice = input(Fore.YELLOW + "What sounds fun? ").lower()
    if choice in destinations:
        place = random.choice(destinations[choice])
        print(Fore.GREEN + f" You should totally check out {place} ")
    else:
        print(Fore.MAGENTA + " I dont know that onetry beaches/mountains/cities!")

def packing_tips():
    place = input(Fore.YELLOW + "Where are you going? ")
    days = input(Fore.YELLOW + "How many days you staying? ")
    print(Fore.CYAN + f"Packing tips for {days} days in {place}")
    print(Fore.GREEN + "- Take clothes you can wear ")
    print(Fore.GREEN + "- dont forget chargers and adapters ")
    print(Fore.GREEN + "- always check the weather before leaving ")

def tell_joke():
    print(Fore.MAGENTA + random.choice(jokes))

def show_weather():
    place = input(Fore.YELLOW + "enter a place: ").lower()
    condition = random.choice(weather_conditions)
    temp = random.randint(15, 35)
    print(Fore.GREEN + f"{place.title()},{condition}, {temp}celwsius")

def show_timezone():
    place = input(Fore.YELLOW + "enter a place: ").lower()
    if place in timezones:
        print(Fore.CYAN + f"{place.title()} timezone  {timezones[place]} ⏰")
    else:
        print(Fore.MAGENTA + " I dont know the timezone for that place.")

def show_climate():
    place = input(Fore.YELLOW + "Enter a place: ").lower()
    if place in climate_info:
        print(Fore.GREEN + f"{place.title()} climate {climate_info[place]}")
    else:
        print(Fore.MAGENTA + "Sorry, no climate available>")

def show_help():
    print(Fore.CYAN + "\nHeres what I can do for you:")
    print(Fore.GREEN + "- recommend  suggest cool travel spots")
    print(Fore.GREEN + "- packing  give packing tips")
    print(Fore.GREEN + "- joke  tell a silly joke")
    print(Fore.GREEN + "- weather  show random weather")
    print(Fore.GREEN + "- time  show timezone")
    print(Fore.GREEN + "- climate  show climate info")
    print(Fore.CYAN + "- exit  say goodbye")


def chat():
    name = greet_user()
    show_help()

    while True:
        command = input(Fore.YELLOW + "\n type(recommend/packing/joke/weather/time/climate/exit) ").lower()

        if "recommend" in command:
            recommend()
        elif "pack" in command:
            packing_tips()
        elif "joke" in command:
            tell_joke()
        elif "weather" in command:
            show_weather()
        elif "time" in command:
            show_timezone()
        elif "climate" in command:
            show_climate()
        elif "help" in command:
            show_help()
        elif "exit" in command or "bye" in command:
            print(Fore.CYAN + "safe travels bye")
            break
        else:
            print(Fore.RED + "i couldntt get you.")


chat()

