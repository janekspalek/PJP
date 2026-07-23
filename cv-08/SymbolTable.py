from Type import Type
from Errors import Errors

class SymbolTable:
    def __init__(self):
        self.values = {}

    def add(self, variable, dtype):
        if(variable in self.values):
            Errors.report(f"Variable '{variable}' was already declared.")
        else:
            self.values[variable] = dtype

    def get(self, variable):
        if variable in self.values:
            return self.values[variable]
        else:
            Errors.report(f"Variable '{variable}' was NOT declared.")
            return Type.ERROR

    def get(self, token):
        name = token.text
        if name in self.values:
            return self.values[name]
        else:
            Errors.report(token, f"Variable '{name}' was NOT declared.")
            return Type.ERROR

    def __setitem__(self, token, type):
        self.values[token.text] = type
