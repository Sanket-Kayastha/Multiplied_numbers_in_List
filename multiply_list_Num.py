n = int(input())
# print(len(n))
number = []

for i in range(n):
    element = input(i+1)
    number.append(element)

# for i in range(len(number)):
#     print(number[i])
# print(number)
product_of_numbers = 1
# print(type(multipleid))
# print(type(number))
for i in number:
    
    product_of_numbers = product_of_numbers*int(i)

print(product_of_numbers)