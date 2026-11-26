def factorial(answer):
    fact = 1
    for x in range(answer, 0, -1):
        fact *= x
    return fact

print("Output: ",factorial(2))
print("Output: ",factorial(4))
print("Output: ",factorial(6))
print("Output: ",factorial(18))

def greet_me(name):
    bati = "Hello, " + name
    return bati

print(greet_me("Jonell"))

def box(number):
    for x in range(number):
        for y in range(number):
            if x == 0 or y == 0 or x == number - 1 or y == number - 1:
                print("*", end= " ")
            else:
                print(" ", end= " ")
        print()
    return number

print(box(6))
