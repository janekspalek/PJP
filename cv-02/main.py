#     -2 + (245 div 3);  // note
# 2 mod 3 * hello

# OP:-
# NUM:2
# OP:+
# LPAR
# NUM:245
# DIV
# NUM:3
# RPAR
# SEMICOLON
# NUM:2
# MOD
# NUM:3
# OP:*
# ID:hello

import sys

def find_number(line, index):
    number = ""

    while index < len(line) and (line[index].isdigit() or line[index].isalpha()):
        number += line[index]
        index += 1

    return number, index

def find_word(line, index):
    word = ""

    while index < len(line) and line[index].isalpha():
        word += line[index]
        index += 1

    return word, index


def tokenize(line: str):
    tokens = []
    index = 0
    while index < len(line):
        char = line[index]
        if char == " ":
            index += 1
            continue
        elif char.isdigit():
            number, newIndex = find_number(line, index)
            index = newIndex
            tokens.append(f"NUM:{number}")
        elif char.isalpha():
            word, newIndex = find_word(line, index)
            index = newIndex

            if word == "div":
                tokens.append("DIV")
            elif word == "mod":
                tokens.append("MOD")
            else:
                tokens.append(f"ID:{word}")

        elif char == "/":
            if index + 1 < len(line) and line[index + 1] == "/":
                return tokens
            else:
                tokens.append(f"OP:/")
                index += 1
        elif char in "+-*":
            tokens.append(f"OP:{char}")
            index += 1
        elif char == "(":
            tokens.append(f"LPAR")
            index += 1
        elif char == ")":
            tokens.append(f"RPAR")
            index += 1
        elif char == ";":
            tokens.append(f"SEMICOL")
            index += 1
        else:
            index += 1
    return tokens
        
text = "2 mod 3 * hello"
print(tokenize(text))
        
