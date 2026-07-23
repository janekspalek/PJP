import sys
from antlr4 import *
from PLC_Lab8_exprLexer import PLC_Lab8_exprLexer
from PLC_Lab8_exprParser import PLC_Lab8_exprParser
from TypeCheckListener import TypeCheckListener
from Errors import Errors


def main():
    if len(sys.argv) > 1:
        input_stream = FileStream(sys.argv[1])
    else:
        input_stream = StdinStream()

    lexer = PLC_Lab8_exprLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = PLC_Lab8_exprParser(stream)
    tree = parser.program()

    if parser.getNumberOfSyntaxErrors() > 0:
        print("Syntax errors found, stopping.")
        return

    listener = TypeCheckListener()
    walker = ParseTreeWalker()
    walker.walk(listener, tree)

    Errors.print_and_clear()


if __name__ == '__main__':
    main()
