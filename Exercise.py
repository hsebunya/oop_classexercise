#The Class: The blueprint (e.g., class Country:).
#The Object: The specific "thing" created from the blueprint (e.g., my_country).
#The Constructor (__init__): This is a special function that "builds" the object and assigns the properties when you create it.
#print(object) helps the terminal display the object information in a readable format.
#the method (def) is where we define the behaviors or actions that the object can perform.



# 1. THE CLASS (The Blueprint)
class Country:
    def __init__(self, name, capital, population, currency, is_landlocked):
        # These are the PROPERTIES (also called Attributes)
        self.name = name
        self.capital = capital
        self.population = population
        self.currency = currency
        self.is_landlocked = is_landlocked
    # THE METHOD (Adding a new action below)
    def get_trading_status(self):
        if self.is_landlocked:
            return f"{self.name} uses land-based trade routes."
        else:
            return f"{self.name} has direct access to sea trade."

# 2. THE OBJECT (An Instance of the Class)
japan = Country("Japan", "Tokyo", 125000000, "Yen", False)
uganda = Country("Uganda", "Kampala", 45741000, "Shilling", True)
kenya = Country("Kenya", "Nairobi", 53771296, "Shilling", False)
congo = Country("Congo", "Kinshasa", 89561403, "Franc", True)
zimbabwe = Country("Zimbabwe", "Harare", 14899980, "Dollar", False)

print(japan.name)  # Output: Japan
print(uganda.name)  # Output: Uganda
print(kenya.name)  # Output: Kenya
print(congo.name)  # Output: Congo
print(zimbabwe.name)  # Output: Zimbabwe

# TEST 1: Testing a landlocked country
print(uganda.get_trading_status()) 
# Expected Output: Uganda uses land-based trade routes.

# TEST 2: Testing a coastal country
print(kenya.get_trading_status()) 
# Expected Output: Kenya has direct access to sea trade.


# ---------------------------------------------------------

class Primate:
    def __init__(self, species, has_tail, lifespan, diet, thumbs):
        self.species = species
        self.has_tail = has_tail
        self.lifespan = lifespan
        self.diet = diet
        self.thumbs = thumbs
    # THE METHOD (Adding a new action below)
    def get_primate_info(self):
        return f"{self.species}: Tail - {self.has_tail}, Lifespan - {self.lifespan}, Diet - {self.diet}, Thumbs - {self.thumbs}"
# 2. THE OBJECT (An Instance of the Class)
gorilla = Primate("Mountain Gorilla", False, 35, "Herbivore", True)
chimpanzee = Primate("Common Chimpanzee", True, 45, "Omnivore", True)
orangutan = Primate("Bornean Orangutan", True, 30, "Frugivore", True)
ape = Primate("Gibbon", True, 25, "Frugivore", True)
human = Primate("Human", False, 80, "Omnivore", True)
# The Call
print(gorilla.get_primate_info())

# The Output in your terminal:
# Mountain Gorilla: Tail - False, Lifespan - 35, Diet - Herbivore, Thumbs - True

# ---------------------------------------------------------

class FloweringPlant:
    def __init__(self, name, sci_name, bloom, sun, native):
        self.name = name
        self.sci_name = sci_name
        self.bloom = bloom
        self.sun = sun
        self.native = native
    #method
    def get_flower_info(self):
        return f"{self.name} ({self.sci_name}): Bloom - {self.bloom}, Sun - {self.sun}, Native - {self.native}"

sunflower = FloweringPlant("Sunflower", "Helianthus annuus", "Summer", "Full Sun", "North America")
daisy = FloweringPlant("Daisy", "Bellis perennis", "Spring", "Full Sun to Partial Shade", "Europe") 
rose = FloweringPlant("Rose", "Rosa", "Spring to Fall", "Full Sun", "Asia")
orchid = FloweringPlant("Orchid", "Orchidaceae", "Varies", "Indirect Light", "Worldwide")
peonie = FloweringPlant("Peony", "Paeonia", "Spring", "Full Sun to Partial Shade", "Asia")

print(daisy.get_flower_info())

# ---------------------------------------------------------

class Smartphone:
    def __init__(self, brand, model, storage, os, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.os = os
        self.battery = battery
    #method
    def get_smartphone_info(self):
        return f"{self.brand} {self.model}: {self.storage}GB, {self.os}, {self.battery}mAh"

iphone = Smartphone("Apple", "iPhone 15", 256, "iOS", 90)
samsung = Smartphone("Samsung", "Galaxy S23", 512, "Android", 85)
nokia = Smartphone("Nokia", "3310", 16, "Feature OS", 120)
google = Smartphone("Google", "Pixel 7", 128, "Android", 80)
tecno = Smartphone("Tecno", "Camon 19", 256, "Android", 75)

# The Calls
print(iphone.get_smartphone_info())
print(samsung.get_smartphone_info())
print(nokia.get_smartphone_info())
print(google.get_smartphone_info())
print(tecno.get_smartphone_info())



# ---------------------------------------------------------

class BankAccount:
    def __init__(self, acct_num, owner, balance, interest, overdrawn):
        self.acct_num = acct_num
        self.owner = owner
        self.balance = balance
        self.interest = interest
        self.overdrawn = overdrawn
    #method
    def get_account_info(self):
        return f"Account {self.acct_num}: Owner - {self.owner}, Balance - {self.balance}, Interest - {self.interest}, Overdrawn - {self.overdrawn}"
#objects
my_savings = BankAccount("12345", "Alex Smith", 1500.00, 0.05, False)
my_checking = BankAccount("67890", "Alex Smith", 500.00, 0.01, False)
my_business = BankAccount("54321", "Alex Smith", 10000.00, 0.03, False)
#the calls
print(my_savings.get_account_info())
print(my_checking.get_account_info())
print(my_business.get_account_info())