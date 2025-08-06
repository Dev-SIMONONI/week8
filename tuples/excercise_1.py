'''
response = ("Mann",4, False)

print(type(response), response)


read = (True, "Welcome", ["email", "username"])
print(type(read))
read = list(read)
print(type(read))
read[0] = False
print(type(read),read)
read = tuple(read)
print(type(read), read)
read.count("Welcome")

a = 1,
print(type(a))

read = (True, "Welcome", ["email", "username"])
print(read[1], read[2][1])

b = [1,"2",3]
alls = b[1] * b[2]
print(alls)

a = (1,2,3)
b = (4,5,6)
print(a+b)
print(b+a)
'''
read = (True, "Welcome", ["email", "username"])
success, message, data = read[:]
print(success, message, data)

Success: True
message:"registration successful"
data: ["email", "username"]

