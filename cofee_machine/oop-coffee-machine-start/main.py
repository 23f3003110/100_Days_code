from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
menu = Menu() # created a manu object to apply the menu class methods


money_machine.report()
coffee_maker.report()

is_on = True
while is_on:  # while machine is on
    options = menu.get_items() # get the items from the menu class and store it in options variable
    choice = input(f"what would you like? ({options})") # got the users choice 
    if choice == "off":
        is_on = False # if the user types off then the machine will turn off
    elif choice == "report":
        money_machine.report() # if the user types report then it will show the report of the money machine
        coffee_maker.report() # if the user types report then it will show the report of the coffee maker
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)
            
    

