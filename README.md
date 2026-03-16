This exercise was handed to us by Osman Buyondo. It was an attempt to help us grasp the concept of classes and objects. 
Using real-world hierarchies is the best way to wrap your head around Object-Oriented Programming (OOP) because "Classes" are essentially just blueprints for things that exist.

Here are five classes, each with five properties, designed to show you how data is structured.

1. Class: Country
This represents the geographic and political attributes of a nation.

name: (String) e.g., "Japan"

capitalCity: (String) e.g., "Tokyo"

population: (Integer) e.g., 125000000

currency: (String) e.g., "Yen"

isLandlocked: (Boolean) e.g., False

2. Class: Primate (Animal Kingdom)
Focusing on biological traits and behaviors within a specific order.

speciesName: (String) e.g., "Mountain Gorilla"

hasTail: (Boolean) e.g., False

averageLifespan: (Integer) Years in the wild.

dietType: (String) e.g., "Herbivore"

opposableThumbs: (Boolean) Usually True for primates.

3. Class: FloweringPlant (Plant Kingdom)
This shows how we can track the lifecycle and needs of a plant.

commonName: (String) e.g., "Sunflower"

scientificName: (String) e.g., Helianthus annuus

bloomSeason: (String) e.g., "Summer"

requiredSunlight: (String) e.g., "Full Sun"

nativeRegion: (String) e.g., "North America"

4. Class: Smartphone (Technology)
A great example of an "Object" we use every day.

brand: (String) e.g., "Apple" or "Samsung"

model: (String) e.g., "Galaxy S24"

storageCapacityGB: (Integer) e.g., 256

operatingSystem: (String) e.g., "Android"

batteryLevel: (Percentage) e.g., 85%

5. Class: BankAccount (Financial)
This is a classic OOP example because it helps explain Methods (actions) like depositing or withdrawing.

accountNumber: (String) A unique identifier.

accountHolderName: (String) e.g., "Alex Smith"

balance: (Decimal) The current amount of money.

interestRate: (Float) e.g., 0.05

isOverdrawn: (Boolean) Whether the balance is below zero.

Why this helps with OOP
In a program, you wouldn't just have one Country. You would use the Country Class to create multiple Objects (instances) like france, brazil, and canada. They all share the same five properties, but they each have different values stored inside them.

Understanding the Method:
A method is simply an action or a "behavior" that belongs to an object.

In your Python code, if the attributes (like name or population) are the nouns that describe the country, the method is the verb that tells the country what to do.

The "Kitchen" Analogy:
The Object: A Toaster.

The Attributes (Data): Its color, brand, and number of slots.

The Method (Action): toast_bread().

Why it's special:
A method is just a function, but it has one "superpower": it has access to all the internal data of the object it belongs to because of that self keyword you used.

In the country class: 
 Here is the simplest way to visualize how a method "talks" to the attributes.

Think of the Attributes as the object's "memory" and the Method as the "voice" that speaks those memories.

The "Talking" Method
Let’s add a method called get_currency_info. Notice how it uses self to reach back into the __init__ and grab the specific currency and name.

Python

class Country:
    def __init__(self, name, capital, population, currency, is_landlocked):
        self.name = name
        self.currency = currency
        # ... other attributes ...

    # The method "talks" to the attributes using self.
    def get_currency_info(self):
        return f"In {self.name}, the legal tender is the {self.currency}."
How the "Conversation" Happens:
The Call: You type uganda.get_currency_info().

The Lookup: Python goes to the uganda object and asks, "What is your name?" (it sees "Uganda") and "What is your currency?" (it sees "Shilling").

The Result: It plugs those specific "memories" into the sentence and hands it back to you.