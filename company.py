name = input("enter the farmer")
quantity = float(input("enter the quantity:"))
liters = int(input("enter the liters:"))
additional_cost = float(input("enter the additional cost:"))
payment = quantity*liters+additional_cost

print("name:",name)
print("quantity:",quantity,"milk")
print("liters:",liters,"per liters")
print("payment",payment)

