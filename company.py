name = input("enter the farmer")
quantity = float(input("enter the quantity:"))
liters = int(input("enter the liters:"))
additional_cost = float(input("enter the additional cost:"))
customer = input("enter the number of customer:")

payment = quantity*liters+additional_cost
customer = int(customer) * 100
customer = int(customer)
        


print("name:",name)
print("quantity:",quantity,"milk")
print("liters:",liters,"per liters")
print("payment",payment)
print("customer:",customer)

