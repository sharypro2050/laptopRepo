with open("laptops.txt") as file:
    lines = file.readlines()
print(lines)
laptops = []
for line in lines:
    laptops.append(line.strip().split(","))
#for list of available laptops 
print('AVAILABLE LAPTOPS')


for i in range(len(lines)):
    lines[i]=lines[i].strip()
sep="-"*120
header="Brand,Model,Processor,RAM,SSD,Graphics,Price,Quantity".split(',')
formateedheader=f'{header[0]:<10}{header[1]:<25}{header[2]:<23}{header[3]:<10}{header[4]:<10}{header[5]:<20}{header[6]:<10}{header[7]:<10}'
print(r"""
 _       __     __                             __           
| |     / /__  / /________  ____ ___  ___     / /_____  
| | /| / / _ \/ / ___/ __ \/ __ `__ \/ _ \   / __/ __ \ ___
| |/ |/ /  __/ / /__/ /_/ / / / / / /  __/  / /_/ /_/ / /    
|__/|__/\___/_/\___/\____/_/ /_/ /_/\___/   \__/\____/     

                 W E L C O M E   T O   L A P T O P   S T O R E 
 """)
print(sep)
print(formateedheader)
print(sep)
for i in range(len(lines)):    
    line=lines[i].split(',')
    print(f'{line[0]:<10}{line[1]:<25}{line[2]:<23}{line[3]:<10}{line[4]:<10}{line[5]:<20}{line[6]:<10}{line[7]:<10}')

from display import show
show()

choice = input("Do you want to BUY or SELL a laptop? ").lower() #Ask buy or sell

#if choice is sell
if choice == "sell":
    print("\n--- SELL A LAPTOP ---")

    brand = input("Brand: ")
    model = input("Model: ")
    processor = input("Processor: ")
    ram = input("RAM: ")
    ssd = input("SSD: ")
    graphics = input("Graphics: ")
    price = input("Price: ")
    qty = input("Quantity: ")

    new_line = f"{brand},{model},{processor},{ram},{ssd},{graphics},{price},{qty}\n"

    with open("laptops.txt", "a") as file:
        file.write(new_line)

    print("\nLaptop added successfully!")


# if choice is buy

elif choice == "buy":

    print("\n--- BUY A LAPTOP ---")

    # Ask customer's name
    customer_name = input("Enter your name: ")

    wanted_laptop = int(input("Enter the number you want to buy: "))
    if wanted_laptop<1  or wanted_laptop>len(laptops):
        print('invalid selection')

    found = laptops[wanted_laptop - 1]
    index = wanted_laptop - 1
    qty = int(found[7])
    
    if qty == 0:
        print("\nThis laptop is OUT OF STOCK!")
        print("\nAvailable alternatives:")
        for lap in laptops:
            if int(lap[7]) > 0:
                print("-", lap[1])
        exit()

    print("\nLaptop is available!")
    print("Price:", found[6])
    print("Available Quantity:", found[7])

    buy_qty = int(input("How many do you want to buy? "))

    if buy_qty > qty:
        print("\nNot enough stock available!")
        exit()

    delivery = input("Do you want home delivery? (yes/no): ").lower()


    
    # update stock in list
    
    new_quantity = qty - buy_qty
    laptops[index][7] = str(new_quantity)

    #
    with open("laptops.txt", "w") as file:
        for lap in laptops:
            file.write(",".join(lap) + "\n")

    print("\nPurchase successful!")


    # for bill calculation
    import datetime
    today = datetime.datetime.now()   # today's date

    unit_price = int(found[6])
    total_price = unit_price * buy_qty

    delivery_charge = 0
    if delivery == "yes":
        delivery_charge = 250
        total_price += 250


    bill_filename = f"{customer_name}_{today.strftime('%Y-%m-%d_%H-%M-%S')}_bill.txt"

    bill_text = (
        "----------LAPTOP STORE BILL --------------\n"
        f"Customer Name: {customer_name}\n"
        f"Date: {today}\n"
        "----------------------------------------\n"
        f"Model: {found[1]}\n"
        f"Processor: {found[2]}\n"
        f"RAM: {found[3]}\n"
        f"SSD: {found[4]}\n"
        f"Graphics: {found[5]}\n"
        f"Unit Price: {unit_price}\n"
        f"Quantity Bought: {buy_qty}\n"
        f"Delivery Charge: {delivery_charge}\n"
        "----------------------------------------\n"
        f"TOTAL AMOUNT: {total_price}\n"
        "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n"
        "Thank you for shopping with us!\n")

    with open(bill_filename, "w") as bill_file:
        bill_file.write(bill_text)

    print(f"\nBill created successfully as '{bill_filename}'!")


else:
    print("Invalid choice! Please enter buy or sell.")

