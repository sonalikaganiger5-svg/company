name = input("Enter the farmer name: ")
quantity = float(input("Enter the quantity: "))
liters = float(input("Enter the liters: "))
additional_cost = float(input("Enter the additional cost: "))
number_of_customers = int(input("Enter the number of customers: "))

payment = quantity * liters + additional_cost
final_payment = payment * number_of_customers

print("name:", name)
print("quantity:", quantity, "milk")
print("liters:", liters, "per liters")
print("payment:", payment)
print("number of customers:", number_of_customers)
print("final total:", final_payment)

