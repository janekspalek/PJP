import sys

def tokenize(text: str):
    tokens = []
    number_buffer = ""
    for char in text:
        if(char.isdigit()):
            number_buffer += char
        
        elif(char in "+-*/"):
            if number_buffer:
                tokens.append(int(number_buffer))
                number_buffer = ""
            tokens.append(char)
        
        elif(char == " "):
            if number_buffer:
                tokens.append(int(number_buffer))
                number_buffer = ""

    if number_buffer:
        tokens.append(int(number_buffer))

    return tokens

def count_line(tokens):
    i = 0
    while i < len(tokens):
        if tokens[i] == '*' or tokens[i] == '/':
            a, operation, b = tokens[i - 1], tokens[i], tokens[i + 1]
            result = a * b if operation == '*' else a // b
            tokens[i - 1: i + 2] = [result]
            i = 0
        else:
            i += 1
    
    i = 0
    while i < len(tokens):
        if tokens[i] == '+' or tokens[i] == '-':
            a, operation, b = tokens[i - 1], tokens[i], tokens[i + 1]
            result = a + b if operation == '+' else a - b
            tokens[i - 1: i + 2] = [result]
            i = 0
        
        else:
            i += 1

    return tokens[0]

n = int(input())

for x in range(n):
    line = sys.stdin.readline().strip()

    try:
        tokens = tokenize(line)
        result = count_line(tokens)
        print(result)
    except:
        print("ERROR")