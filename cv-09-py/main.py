import sys
from antlr4 import *
from PLC_Lab9_exprLexer import PLC_Lab9_exprLexer
from PLC_Lab9_exprParser import PLC_Lab9_exprParser
from TypeCheckingListener import TypeCheckingListener
from CodeGenerator import CodeGenerator
from Errors import Errors


def main():
    if len(sys.argv) > 1:
        input_stream = FileStream(sys.argv[1], encoding='utf-8')
    else:
        input_stream = StdinStream()

    lexer = PLC_Lab9_exprLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = PLC_Lab9_exprParser(stream)
    tree = parser.program()

    if parser.getNumberOfSyntaxErrors() > 0:
        print("Syntax errors found, stopping.")
        return

    type_checker = TypeCheckingListener()
    walker = ParseTreeWalker()
    walker.walk(type_checker, tree)

    if Errors.count() > 0:
        Errors.print_and_clear()
    else:
        generator = CodeGenerator(type_checker.types, type_checker.symbol_table)
        result = generator.visit(tree)
        if result:
            print(result)


if __name__ == '__main__':
    main()
