
class Customer:
    
    def __init__(self):
        self.name = ""
        self.is_member = False
        
class Membership:
    membership_list = ['alice', 'bob', 'charlie']
    loyalty_accounts = {}
    discount = 0.1 # 10%
    free_drink_cost = 100
    points_per_dollar = 1
    
    def CheckMembership(name):
        if name in Membership.membership_list:
            return True
        return False
    
    def CheckLoyaltyMember(name):
        if name in Membership.loyalty_accounts.keys():
            return True
        return False
    
    def CanUsePoints(name, size):
        if size != "small":
            print("Drink size is not eligble for free drink deal")
            return False
        if Membership.CheckLoyaltyMember(name):
            points = Membership.loyalty_accounts[name]
            if points >= Membership.free_drink_cost:
                print("Drink is eligble for free drink deal")
                return True
            else:
                print("Not enough points for free drink deal")
                return False
        
    def RedeemFreeDrink(name):
        Membership.loyalty_accounts[name] -= Membership.free_drink_cost
        print("Points redeemed")
        print("Remaining points:{Membership.loyalty_accounts[name]}")
        
    def UpdatePoints(name, amount_spent):
        points_earned = amount_spent // Membership.points_per_dollar
        print(f"Points Earned: {points_earned}")
        Membership.loyalty_accounts[name] += points_earned
        print(f"New Point total: {Membership.loyalty_accounts[name]}")
    
    def PrintLoyaltyAccounts():
        print("\n=== Loyalty Accounts ===")
        for name, points in Membership.loyalty_accounts.items():
            print(f"{name.title()}: {points} points")
        print("========================\n")
    
class Menu:
    drinks = {
        'latte': 4.50,
        'cappuccino' : 4.25,
        'espresso' : 3.50,
        'americano' : 3.75,
        'mocha' : 5.00
    }
    
    addons = {
        'extra shot' : 1.00,
        'whipped cream' : 0.75
    }
    
    milks = {
        'oat milk' : 0.50,
        'almond milk' : 0.50,
        'whole milk' : 0,
        'skim milk' : 0,
        'none' : 0
    }
    
    def PrintMenu():
        print("\nAvailable drinks:")
        for name, price in Menu.drinks.items():
            print(f"{name} : ${price:.2f}")
            
    def PrintAddons():
        print("\nAddons:")
        for name, price in Menu.addons.items():
            print(f"{name}, ${price:.2f}")
            
    def PrintMilks():
        print("\nMilk options:")  
        for name, price in Menu.milks.items():
            print(f"{name}, ${price:.2f}")
            
class DrinkItem:
    sizes = {"small" : 1.0, "medium" : 1.3, "large" : 1.6}
    
    def __init__(self):
        self.name = ""
        self.base_price = 0
        self.total_price = 0
        self.free_drink = False
        self.size = ""
        self.addons = {}
        
    def CalculateTotalPrice(self, is_member):
        if self.free_drink:
            self.total_price = 0
            return
        
        self.total_price = self.base_price * DrinkItem.sizes[self.size]
        for addon in self.addons.values():
            self.total_price += addon
        if is_member:
            self.total_price -= self.total_price * Membership.discount
            
class Order:
    
    def __init__(self):
        self.items = []
        self.total = 0
        self.payment = 0
        self.change = 0.0
        
    def CalculateTotal(self, is_member):
        for item in self.items:
            item.CalculateTotalPrice(is_member)
            self.total += item.total_price
            self.total = round(self.total, 2)

    def AcceptPayment(self, payment):
        self.payment += payment
        if  self.payment >= self.total:
            self.change = self.payment - self.total
            print("Payment accepted")
            print(f"Customer change ${self.change:.2f}")
        else:
            print("Insufficient payment")
            print(f"\nCurrent amount payed: ${self.payment:.2f}")
    
    def PrintItems(self):
        print("Drinks:")
        for drink in self.items:
            print(f" {drink.name.title()} - {drink.size}")
            print(" addons:")
            for addon in drink.addons.keys():
                print(f"  {addon}")
        print()
                
    
class OrderSystem:
    """UI. prompts and processes user input"""
    
    
    def PromptItem(customer_name, staff_order):
        #Add Drink
        drink = DrinkItem()
        drink.name = OrderSystem.PromptSelectDrink()
        drink.base_price = Menu.drinks[drink.name]
        drink.size = OrderSystem.PromptSelectSize()
        drink.addons = drink.addons | OrderSystem.PromptMilkChoice()
        drink.addons = drink.addons | OrderSystem.PromptAddons()
        
        if staff_order:
            drink.free_drink = True
        else:
            #Use loyalty points?
            if Membership.CanUsePoints(customer_name, drink.size):
                drink.free_drink = OrderSystem.PromptUsePoints()
            if drink.free_drink:
                Membership.RedeemFreeDrink(customer_name)
        
        return drink
        
    def PromptSelectDrink():
        drink_name = ""
        Menu.PrintMenu()
        while True:
            drink_name = input("\nDrink: ").strip().lower()
            if drink_name in Menu.drinks.keys():
                return drink_name
            print("Error: Item not on menu")

    def PromptSelectSize():
        drink_size = ""
        while True:
            drink_size = input("\nSelect size (small, medium, large): ").strip().lower()
            if drink_size in DrinkItem.sizes.keys():
                return drink_size
            print("Error, size is not avaliable")

    def PromptMilkChoice():
        addon = {}
        while True:
            Menu.PrintMilks()
            milk_type = input().strip().lower()
            if milk_type in Menu.milks:
                addon[milk_type] = Menu.milks[milk_type]
                break
            print("Error, milk not avaliable")
        return addon
    
    def PromptAddons():
        addons = {}
        for addon in Menu.addons.keys():
            while True:
                add_extra = input(f"\nadd {addon}? (y/n): ").strip().lower()
                if add_extra == "y":
                    addons.update({addon : Menu.addons[addon]})
                    break
                elif add_extra == "n":
                    break
                print("Error, input should be y or n")
        return addons   
        
    def PromptUsePoints():
        while True:
            use_points = input("\nRedeem loyalty points for free drink? (y/n): ").strip().lower()
            if use_points == "y":
                return True
            elif use_points == "n":
                return False
            print("Error, input should be y or n")
    
    def PromptOrderAnotherDrink():
        while True:
            order_another = input("\nOrder another drink? (y/n): ").strip().lower()
            if order_another == "y":
                return True
            elif order_another == "n":
                return False
            print("Error, input should be y or n")
    
    def PromptPayment(total):
        print(f"Order Total: ${total:.2f}")    
        while True:
            payment = input("payment: ").lower().strip()      
            try:
                return float(payment)
            except ValueError:
                print("Error, payment must be a numerical value")
    
    def PrintReciept(customer, order, staff_order):
        if staff_order:
            OrderSystem.PrintStaffReciept(order)
            return
        
        print("\n--- Receipt ---")
        print(f"Customer: {customer.name.title()}")
        order.PrintItems()
        
        if customer.is_member:
            print("Member discount applied")
        print(f"Total: ${order.total:.2f}")
        print("Thank you!")
        print("---------------\n")
    
    def PrintStaffReciept(order):
        print("\n--- Receipt ---")
        order.PrintItems()
        print("Staff order: $0.00")
        print("Recorded for inventory.\n")


class SalesTracker():
    daily_sales = 0.0
    order_count = 0
    
    def ResetDay():
        SalesTracker.daily_sales = 0
        SalesTracker.order_count = 0
        print("Daily counters reset.\n")
        
    def UpdateSales(total):
        SalesTracker.daily_sales += total
        SalesTracker.order_count += 1
        
    def DailyReport():
        """Print and save daily sales report."""
        print("\n=== Daily Sales Report ===")
        print(f"Total orders: {SalesTracker.order_count}")
        print(f"Total sales: ${SalesTracker.daily_sales:.2f}")
        
        if SalesTracker.order_count > 0:
            avg_order = SalesTracker.daily_sales / SalesTracker.order_count
            print(f"Average order: ${avg_order:.2f}")
        
        # Save to file
        try:
            with open('daily_sales.txt', 'a') as f:
                f.write(f"Orders: {SalesTracker.order_count},\
                        Sales: ${SalesTracker.daily_sales:.2f}\n")
            print("Report saved to daily_sales.txt")
        except:
            print("Error: Could not save report")
        
        print("=========================\n")