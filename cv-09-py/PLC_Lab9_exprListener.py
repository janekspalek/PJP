# Generated from PLC_Lab9_expr.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PLC_Lab9_exprParser import PLC_Lab9_exprParser
else:
    from PLC_Lab9_exprParser import PLC_Lab9_exprParser

class PLC_Lab9_exprListener(ParseTreeListener):

    def enterProgram(self, ctx:PLC_Lab9_exprParser.ProgramContext):
        pass

    def exitProgram(self, ctx:PLC_Lab9_exprParser.ProgramContext):
        pass

    def enterDeclaration(self, ctx:PLC_Lab9_exprParser.DeclarationContext):
        pass

    def exitDeclaration(self, ctx:PLC_Lab9_exprParser.DeclarationContext):
        pass

    def enterPrintExpr(self, ctx:PLC_Lab9_exprParser.PrintExprContext):
        pass

    def exitPrintExpr(self, ctx:PLC_Lab9_exprParser.PrintExprContext):
        pass

    def enterParens(self, ctx:PLC_Lab9_exprParser.ParensContext):
        pass

    def exitParens(self, ctx:PLC_Lab9_exprParser.ParensContext):
        pass

    def enterAssignment(self, ctx:PLC_Lab9_exprParser.AssignmentContext):
        pass

    def exitAssignment(self, ctx:PLC_Lab9_exprParser.AssignmentContext):
        pass

    def enterAddSub(self, ctx:PLC_Lab9_exprParser.AddSubContext):
        pass

    def exitAddSub(self, ctx:PLC_Lab9_exprParser.AddSubContext):
        pass

    def enterId(self, ctx:PLC_Lab9_exprParser.IdContext):
        pass

    def exitId(self, ctx:PLC_Lab9_exprParser.IdContext):
        pass

    def enterFloat(self, ctx:PLC_Lab9_exprParser.FloatContext):
        pass

    def exitFloat(self, ctx:PLC_Lab9_exprParser.FloatContext):
        pass

    def enterInt(self, ctx:PLC_Lab9_exprParser.IntContext):
        pass

    def exitInt(self, ctx:PLC_Lab9_exprParser.IntContext):
        pass

    def enterMulDivMod(self, ctx:PLC_Lab9_exprParser.MulDivModContext):
        pass

    def exitMulDivMod(self, ctx:PLC_Lab9_exprParser.MulDivModContext):
        pass

    def enterPrimitiveType(self, ctx:PLC_Lab9_exprParser.PrimitiveTypeContext):
        pass

    def exitPrimitiveType(self, ctx:PLC_Lab9_exprParser.PrimitiveTypeContext):
        pass


del PLC_Lab9_exprParser
