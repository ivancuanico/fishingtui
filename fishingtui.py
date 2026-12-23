import json
from pathlib import Path
import random
import time

data_folder = Path(__file__).parent / "data.json"

VALUE_SCALE = 5000
bal = 0

store = {
    "Quick-Cast Rod": 3000,
    "Lucky Lure": 5000,
    "Multi-Hook Rod": 7000
}

cooldown_duration = 3
last_input = 0

fishes = [
    ("coelacanth", 0.01),
    ("greatwhiteshark", 0.02),
    ("megalodon", 0.001),
    ("whaleshark", 0.03),
    ("sawfish", 0.05),
    ("oarfish", 0.08),
    ("anglerfish", 0.1),
    ("giant_squid", 0.12),
    ("mantaray", 0.2),
    ("hammerheadshark", 0.3),
    ("tigershark", 0.4),
    ("swordfish", 0.6),
    ("bluefin_tuna", 0.8),
    ("marlin", 1.0),
    ("barracuda", 1.5),
    ("pufferfish", 2.0),
    ("lionfish", 2.5),
    ("morayeel", 3.0),
    ("electric_eel", 3.5),
    ("catfish", 4.0),
    ("salmon", 5.0),
    ("trout", 6.0),
    ("carp", 7.0),
    ("snapper", 8.0),
    ("grouper", 9.0),
    ("clownfish", 10.0),
    ("angelfish", 12.0),
    ("goldfish", 15.0),
    ("sardine", 20.0),
    ("anchovy", 25.0)
]
weights_by_name = dict(fishes)

item_inventory = {}

fish_inventory = {}

if data_folder.exists():
    try:
        with open(data_folder, "r") as file:
            loaded_data = json.load(file)
            item_inventory = loaded_data["item_inventory"]
            fish_inventory = loaded_data["fish_inventory"]
            bal = loaded_data["balance"]
            
    except json.JSONDecodeError:
        item_inventory = {}
        fish_inventory = {}
        bal = 0
else:
    item_inventory = {}
    fish_inventory = {}
    bal = 0

def fish():
    items, weights = zip(*fishes)

    fish_name, fish_weight = random.choices(fishes, weights = weights, k=1)[0]
    lucky_lure = random.choices(fishes, weights = weights, k=1)
    multihook = random.choices(fishes, weights = weights, k=3)

    if "Multi-Hook Rod" in item_inventory:
        for fish_name, fish_weight in multihook:
            fish_inventory[fish_name] = fish_inventory.get(fish_name, 0) + 1
            print(f"You caught a {fish_name}!")
        return
    elif "Lucky Lure" in item_inventory:
        for fish_name, fish_weight in lucky_lure:
            if fish_weight <= 10:
                fish_weight += 1000 # temp debug chance
        
        fish_inventory[fish_name] = fish_inventory.get(fish_name, 0) + 1
        print(f"You caught a {fish_name}!")
        return
    else:
        print(f"You caught a {fish_name}!")
        fish_inventory[fish_name] = fish_inventory.get(fish_name, 0) + 100
        return

def shop():
    global bal
    
    print("\n", "==== SHOP ====")
    for item, item_price in store.items():
        print(f"{item} (${item_price})")
        
    item_purchase = input("\nEnter the name of the item you want to buy: ")
    
    if item_purchase in store:
        item_price = store[item_purchase]
        
        if item_price > bal:
            print(f"\n[ERROR] You only have ${bal}, sell for more cash!")
            return
        else:
            bal = bal - item_price
            item_inventory[item_purchase] = store[item_purchase]
            print(f"\nYou have bought {item_purchase}. | Balance: ${bal}")
    else:
        print("[ERROR] Item not found.")

def show_inventory():
    for fish_name, fish_quantity in fish_inventory.items():
        print(f"Fish: {fish_name} (x{fish_quantity})")
    for item_name, item_price in item_inventory.items():
        print(f"Item: {item_name}")

def sell():
    global bal
    
    if not fish_inventory: 
        print("\nYou haven't fished yet")
        return
    
    show_inventory()
    try:
        whichfish = input("\nType what fish to sell: ")
        fish_amount = fish_inventory[whichfish]
    except:
        print("[ERROR] Fish not found.")
        return
    
    if whichfish in fish_inventory:
        try:
            if fish_amount > 1:
                fishquantity = int(input(f"How many {whichfish} would you like to sell?: "))
            else:
                fishquantity = 1
            
            if fishquantity <= 0:
                print(f"[ERROR] You cannot sell less than 0 {whichfish}.")
                return
            
            elif fishquantity > fish_inventory[whichfish]:
                print(f"[ERROR] You don't have enough {whichfish}") 
                return
            
        except ValueError:
            print("[ERROR] Input a number.")
            return
        
        weight = weights_by_name[whichfish]
        payout = round(VALUE_SCALE / weight)
        quantitypayout = payout * fishquantity
        
        print(f"\nYou have received ${quantitypayout} from selling {whichfish} (x{fishquantity})!")
        
        fish_inventory[whichfish] -= fishquantity
        bal = bal + quantitypayout
        
        if fish_inventory[whichfish] <= 0:
            del fish_inventory[whichfish]
    else:
        print("\n[ERROR] Unknown Fish")
        
def sellall():
    global bal
    global cooldown_duration
    
    if not fish_inventory:
        print("[ERROR] You do not have fishes in your inventory.")
        return
    
    for fish_name, quantity in list(fish_inventory.items()):
        if fish_name in weights_by_name:
            weight = weights_by_name[fish_name]
            payout = round(VALUE_SCALE / weight)
            quantitypayout = payout * quantity
            
            bal = bal + quantitypayout
            fish_inventory.pop(fish_name)
            print(f"Sold {fish_name} (x{quantity}) for ${quantitypayout}")

        else:
            print("[ERROR]")  

def balance():  
    print(f"Balance: ${bal}")    

def menu():
    print("""
===== Fishing Quest =====
        
1. Fish
2. Shop
3. Inventory
4. Sell
5. Check Balance
""")
    
while True:
    
    save_data = {
    "item_inventory": item_inventory,
    "fish_inventory": fish_inventory,
    "balance": bal
}
    
    with open(data_folder, 'w') as file:
        json.dump(save_data, file, indent=4)
    
    menu()
    
    try:
        option = int(input("Choose an Option: "))
    except ValueError:
        print("[ERROR] Unknown action, please try entering a number.")
        continue
        
    
    if option == 1:
        current_time = time.time()
        wait = current_time - last_input
    
        if "Quick-Cast Rod" in item_inventory:
            active_cooldown = 1.5
        else:
            active_cooldown = cooldown_duration # will be fixed
        
        if wait < active_cooldown:
            seconds = round(active_cooldown - wait, 1)
            print(f"\n\n[COOLDOWN] Wait {seconds} second.")
        else:
            last_input = current_time
            time.sleep(1.5)
            fish()
        
    elif option == 2:
        shop()
    
    elif option == 3:
        show_inventory()
        
    elif option == 4:
        sell()    
        
    elif option == 5:
        balance()
        
    elif option == 6:
        sellall()
        
    else:
        print("[ERROR] Unknown Action, Please choose from the menu!")