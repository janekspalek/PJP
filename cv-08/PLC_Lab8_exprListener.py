# Generated from PLC_Lab8_expr.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PLC_Lab8_exprParser import PLC_Lab8_exprParser
else:
    from PLC_Lab8_exprParser import PLC_Lab8_exprParser

# This class defines a complete listener for a parse tree produced by PLC_Lab8_exprParser.
class PLC_Lab8_exprListener(ParseTreeListener):


    # Enter a parse tree produced by PLC_Lab8_exprParser#program.
    def enterProgram(self, ctx:PLC_Lab8_exprParser.ProgramContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#program.
    def exitProgram(self, ctx:PLC_Lab8_exprParser.ProgramContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#declaration.
    def enterDeclaration(self, ctx:PLC_Lab8_exprParser.DeclarationContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#declaration.
    def exitDeclaration(self, ctx:PLC_Lab8_exprParser.DeclarationContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#printExpr.
    def enterPrintExpr(self, ctx:PLC_Lab8_exprParser.PrintExprContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#printExpr.
    def exitPrintExpr(self, ctx:PLC_Lab8_exprParser.PrintExprContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#parens.
    def enterParens(self, ctx:PLC_Lab8_exprParser.ParensContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#parens.
    def exitParens(self, ctx:PLC_Lab8_exprParser.ParensContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#assignment.
    def enterAssignment(self, ctx:PLC_Lab8_exprParser.AssignmentContext):
        self.symbols[ctx.IDENTIFIER().getText()] = 'Int'
     
    

    # Exit a parse tree produced by PLC_Lab8_exprParser#assignment.
    def exitAssignment(self, ctx:PLC_Lab8_exprParser.AssignmentContext):

        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#addSub.
    def enterAddSub(self, ctx:PLC_Lab8_exprParser.AddSubContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#addSub.
    def exitAddSub(self, ctx:PLC_Lab8_exprParser.AddSubContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#id.
    def enterId(self, ctx:PLC_Lab8_exprParser.IdContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#id.
    def exitId(self, ctx:PLC_Lab8_exprParser.IdContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#float.
    def enterFloat(self, ctx:PLC_Lab8_exprParser.FloatContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#float.
    def exitFloat(self, ctx:PLC_Lab8_exprParser.FloatContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#int.
    def enterInt(self, ctx:PLC_Lab8_exprParser.IntContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#int.
    def exitInt(self, ctx:PLC_Lab8_exprParser.IntContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#mulDiv.
    def enterMulDiv(self, ctx:PLC_Lab8_exprParser.MulDivContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#mulDiv.
    def exitMulDiv(self, ctx:PLC_Lab8_exprParser.MulDivContext):
        pass


    # Enter a parse tree produced by PLC_Lab8_exprParser#primitiveType.
    def enterPrimitiveType(self, ctx:PLC_Lab8_exprParser.PrimitiveTypeContext):
        pass

    # Exit a parse tree produced by PLC_Lab8_exprParser#primitiveType.
    def exitPrimitiveType(self, ctx:PLC_Lab8_exprParser.PrimitiveTypeContext):
        pass



del PLC_Lab8_exprParser