
#Penjumlahan
def add(x,y):
    return x+y

#pengurangan
def substraction(x,y):
    return x-y

#perkalian
def multiplication(x,y):
    return x*y

#pembagian
def divide(x,y):
    if y == 0:
        return f"error: division by zero"
    return x/y

#pangkat
def exponential(base,exponent):
    return base ** exponent

#mod/sisa pembagian
def modulus(x,y):
    return x%y

print('====== SIMPLE CALCULATOR ======\n'
      'choose operation number first : \n'
      'Input 1 for ADD\n'
      'Input 2 for SUBSTRACTION\n'
      'Input 3 for MULTIPLY\n'
      'Input 4 for DIVIDE\n'
      'Input 5 for EXPONENTIAL\n'
      'Input 6 for MODULUS1')
print('===============================')
op = input(f'input your choice of operation number: 1 / 2 / 3 / 4 / 5 / 6 \n : ')
print('===============================')
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if op == '1':
    result = add(a,b)
elif op == '2':
    result = substraction(a,b)
elif op == '3':
    result = multiplication(a,b)
elif op == '4':
    result = divide(a,b)
elif op == '5':
    result = exponential(a,b)
elif op == '6':
    result = modulus(a,b)
else:
    result = f'invalid choice operator number input'

print(result)