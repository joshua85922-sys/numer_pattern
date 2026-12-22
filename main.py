def number_pattern(n):
    if type(n) != int:
        return "Argument must be an integer value."
    
    if n < 1:
        return "  Argument must be an integer greater than 0."

    number = []
    for i in range(1, n + 1):
        number.append(str(i))
    return " ".join(number)

print(number_pattern(5))
print(number_pattern(20))