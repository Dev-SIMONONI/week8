'''
items = ["apple", "soap","biscuit"]
prices = [1000, 650, 270]

expense = {}
expense[items[0]] = prices[0]
expense[items[1]] = prices[1]
expense[items[2]] = prices[2]
print(expense["apple"])
expenses = dict(zip(items,prices))
print(expenses)
 '''
grades = [('Godiya', 'A'), ('Tanko', 'B'), ('Panshak','C'), ('Bella', 'B')]

gradesAll = dict(grades)
print(gradesAll["Godiya"])

'''
kolo = ([[1, "one"], [2, "two"]])
kilo = dict(kolo)
print(type(kilo), kilo)
print(kilo.items())


Cart={"Bread":1, "Milk":2}
aaron = Cart
isaac = Cart

aaron["milo"] = 2
isaac["oil"] = 1

print(Cart)
print(aaron)
print(isaac)
'''
'''
Carts ={}
timon =Carts.copy()
moses = Carts.copy()
nen = Carts.copy()

timon["bread"] = 3
moses["milo"]= 4
nen["oil"] = 1
Carts.update({"timon":timon})
Carts.update({"moses":moses})
Carts.update({"nen":nen})
print(timon,moses,nen)
print(Carts)
timon.clear()
moses.clear()
nen.clear()
print(timon,moses,nen)
print(Carts)
'''
