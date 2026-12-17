
#Q3. Write a function that takes a number and returns its square and cube.

def calculate(num):
    square = num * num
    cube = num * num * num
    return square, cube

s, c = calculate(5)

print("Square =", s)
print("Cube =", c)