from Classes import *

def take_order(staff_order):
    """Order function. Handles customer orders"""
    #Create order and customer
    order = Order()
    customer = Customer()
    customer.name = input("Customer Name:" ).strip().lower()
    customer.is_member = Membership.CheckMembership(customer.name)
    
    #Order Drinks
    while True:
        order.items.append(OrderSystem.PromptItem(customer.name, staff_order))        
        
        if OrderSystem.PromptOrderAnotherDrink() != True:
            break
    
    print()
    order.CalculateTotal(customer.is_member)
    
    #Customer payment
    while order.payment < order.total:
        order.AcceptPayment(OrderSystem.PromptPayment(order.total))
        
    if Membership.CheckLoyaltyMember(customer.name):
        Membership.UpdatePoints(customer.name, order.total)
    OrderSystem.PrintReciept(customer, order, staff_order)
    SalesTracker.UpdateSales(order.total)
  
#Changed to use take_order function
def staff_order():
    """Handle staff drinks - free but track for inventory."""
    print("\n=== Staff Order ===")
    take_order(True)
       
#Moved to SalesTracker class
def daily_report():
    SalesTracker.DailyReport()
    
#Moved to SalesTracker class
def reset_day():
    SalesTracker.ResetDay()
    
#Moved to Membership class
def view_loyalty():
    Membership.PrintLoyaltyAccounts()
    
def main_menu():
    """Main program loop."""
    while True:
        print("\n======= Coffee Shop POS =======")
        print("1. Take Order")
        print("2. Staff Order (Free)")
        print("3. Daily Report")
        print("4. View Loyalty Accounts")
        print("5. Reset Daily Counters")
        print("6. Exit")
        print("===============================")
        
        choice = input("Choice: ").strip()
        
        if choice == '1':
            take_order(False)
        elif choice == '2':
            staff_order()
        elif choice == '3':
            daily_report()
        elif choice == '4':
            view_loyalty()
        elif choice == '5':
            reset_day()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Error: Invalid choice")

main_menu()