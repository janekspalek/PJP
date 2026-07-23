from antlr4 import *
from PLC_Lab8_exprListener import PLC_Lab8_exprListener
from PLC_Lab8_exprParser import PLC_Lab8_exprParser
from SymbolTable import SymbolTable
from Errors import Errors
from Type import Type


class TypeCheckListener(PLC_Lab8_exprListener):

    def __init__(self):
        self.symbol_table = SymbolTable()
        self.types = {}  # maps ctx -> Type

    # --- Declarations ---

    def exitDeclaration(self, ctx: PLC_Lab8_exprParser.DeclarationContext):
        type_token = ctx.primitiveType().type_
        if type_token.type == PLC_Lab8_exprParser.INT_KEYWORD:
            var_type = Type.INT
        else:
            var_type = Type.FLOAT

        for id_token in ctx.IDENTIFIER():
            self.symbol_table.add(id_token.getSymbol(), var_type)

    # --- Leaf expressions ---

    def exitInt(self, ctx: PLC_Lab8_exprParser.IntContext):
        self.types[ctx] = Type.INT

    def exitFloat(self, ctx: PLC_Lab8_exprParser.FloatContext):
        self.types[ctx] = Type.FLOAT

    def exitId(self, ctx: PLC_Lab8_exprParser.IdContext):
        self.types[ctx] = self.symbol_table.get(ctx.IDENTIFIER().getSymbol())

    def exitParens(self, ctx: PLC_Lab8_exprParser.ParensContext):
        self.types[ctx] = self.types[ctx.expr()]

    # --- Binary arithmetic ---

    def exitAddSub(self, ctx: PLC_Lab8_exprParser.AddSubContext):
        left = self.types[ctx.expr(0)]
        right = self.types[ctx.expr(1)]
        if left == Type.ERROR or right == Type.ERROR:
            self.types[ctx] = Type.ERROR
        elif left == Type.FLOAT or right == Type.FLOAT:
            self.types[ctx] = Type.FLOAT
        else:
            self.types[ctx] = Type.INT

    def exitMulDiv(self, ctx: PLC_Lab8_exprParser.MulDivContext):
        left = self.types[ctx.expr(0)]
        right = self.types[ctx.expr(1)]

        if ctx.op.type == PLC_Lab8_exprParser.MOD:
            if left == Type.ERROR or right == Type.ERROR:
                self.types[ctx] = Type.ERROR
            elif left != Type.INT or right != Type.INT:
                Errors.report(ctx.op, "Module can be used only with integers.")
                self.types[ctx] = Type.ERROR
            else:
                self.types[ctx] = Type.INT
        else:
            if left == Type.ERROR or right == Type.ERROR:
                self.types[ctx] = Type.ERROR
            elif left == Type.FLOAT or right == Type.FLOAT:
                self.types[ctx] = Type.FLOAT
            else:
                self.types[ctx] = Type.INT

    # --- Assignment ---

    def exitAssignment(self, ctx: PLC_Lab8_exprParser.AssignmentContext):
        id_token = ctx.IDENTIFIER().getSymbol()
        var_type = self.symbol_table.get(id_token)
        expr_type = self.types[ctx.expr()]

        if var_type == Type.ERROR or expr_type == Type.ERROR:
            self.types[ctx] = Type.ERROR
            return

        if var_type == Type.INT and expr_type == Type.FLOAT:
            Errors.report(
                id_token,
                f"Variable '{id_token.text}' type is int, but the assigned value is float."
            )
            self.types[ctx] = Type.ERROR
        else:
            # int assigned to float is ok (implicit conversion)
            self.types[ctx] = var_type
