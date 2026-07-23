from Type import Type
from Errors import Errors

class SymbolTable:
    def __init__(self):
        self._table = {}

    def add(self, token, type):
        name = token.text
        if name in self._table:
            Errors.report(token, f"Variable '{name}' was already declared.")
        else:
            self._table[name] = type

    def get(self, token):
        name = token.text
        if name in self._table:
            return self._table[name]
        else:
            Errors.report(token, f"Variable '{name}' was NOT declared.")
            return Type.ERROR

    def set(self, token, type):
        self._table[token.text] = type
