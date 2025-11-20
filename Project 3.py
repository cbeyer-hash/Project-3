#step 1: add new order to the queue
#step 2: complete the next order
#step 3: undo the last order
#step 4: display the queue of current orders
#step 5: display all orders ever done
#step 6: count the number of total orders ever(use a recursive funct to count
# exit
#for the main menu, implement each option for example option 1 creates new order
#make a check to ensure the user only used valid inputs, 1-7
from collections import deque

class order:
    """contains order inro"""
    def __init__(self, order_number:int, Customer_name:str, product:str):
        self.order_number = order_number
        self.Customer_name = Customer_name
        self.product = product
orders=deque() #current orders
finished_orders=[] #finished up
order_history=[] #history of ords
amount_of_orders=0 #keeps track of orders
print(orders)

#upcoming is for numbet 6
def count_orders_recursive(orders_list):
    if not orders_list:
        return 0
    return 1+ count_orders_recursive(orders_list[1:])


def display_menu():
    print("\n--welcome to the order management system buddy boy!")
    print("1: add some new order to queue")
    print("2: complete the next one")
    print("3: undo the previous order")
    print("4: display the queue of current orders in progress")
    print("5; display every order done before now")
    print("6: count each order done before now")
    print("7: L.E.A.V.E")
while True:
    display_menu() #displays the menu
    try: #so choices 1-7 can only be used
        answer=int(input("choose an option(1-7)"))
    except ValueError: #its an integer so a value error is needed
        print("That is not a valid option, please enter 1-7")
        continue
    if answer==1:
        name=input("enter the name for the new customer") #had this as a == for a while, took a bit to realize error
        product=input("enter the name for the new customer's product")
        if not name or not product:
            print("you need both fields to be entered")
            continue
        amount_of_orders+=1 #adds to the orders
        fresh_order=order(amount_of_orders,name, product)
        orders.append(fresh_order) #to add the name to orders queue
        order_history.append(fresh_order) #to add to the order history
        print(f"order for {fresh_order} added to the queue, now wait your damn turn")
    else:
        print("order name can't be empty, who are you? why are you here? do you exist?") #incase it is empty
    if answer==2: #complete the next order
        if orders:
            finished_up=orders.popleft() #to take away the order from orderd
            finished_down=orders.append(finished_up) #and put it in finished
            print(f"order {finished_up} has been...well..finished up")
        else:
            print("order not found")
    if answer==3:
        if finished_orders:
            incomplete=finished_orders.pop() #takes the last competed order
            orders.appendleft(incomplete)  #puts em in front
            print(f"order undone and put back in the queue: {incomplete}")
        else:
            print("no orders left to undo at the moment, congrats kid")
    if answer==4: #this is to display all current orders
        if orders:
            print("current orders in progress:")
            for o in orders: #counts the orders
                print(f"-{0}")
        else:
            print("you don't have any orders at the moment")
    if answer==5:
        if finished_orders:
            print("all orders are finished!")
            for o in finished_orders:
                print(f"-{o}")
        else:
            print("HOW DARE YOU TAKE A BREAK WHEN YOU HAVE ORDERS LEFT!? GET BACK TO WORK!!!")
    if answer==6:
        amount=count_orders_recursive(order_history) #the recursive funct
        print(f"the total amount of orders ever placed are {amount}")
    if answer==7:
        print("GTHO OF MY ESTABLISHMENT! WHY ARE YOU STILL HERE!?")
        break
#yes i do make this sound more unhinged over time why do you ask?