#Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.
#Formula: F = (C × 9/5) + 32

def temp_celcius():
    celcius = [10, 20, 30, 40]
    fahrenheit = list(map(lambda c: (c * 9/5) + 32, celcius))
    print("Fahrenheit:", fahrenheit)

temp_celcius()