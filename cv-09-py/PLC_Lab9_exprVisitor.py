# Generated from PLC_Lab9_expr.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PLC_Lab9_exprParser import PLC_Lab9_exprParser
else:
    from PLC_Lab9_exprParser import PLC_Lab9_exprParser

class PLC_Lab9_exprVisitor(ParseTreeVisitor):

    def visitProgram(self, ctx:PLC_Lab9_exprParser.ProgramContext):
        return self.visitChildren(ctx)

    def visitDeclaration(self, ctx:PLC_Lab9_exprParser.DeclarationContext):
        instructions = ""

        dtype = self.visit(ctx.primitiveType())
        for var in ctx.IDENTIFIER():
            name = var.getText()
            instructions += f"{name} = {dtype}\n"
            instructions += f"print('{name} =', {name})\n"

        return instructions

    def visitPrintExpr(self, ctx:PLC_Lab9_exprParser.PrintExprContext):
        return self.visitChildren(ctx)

    def visitParens(self, ctx:PLC_Lab9_exprParser.ParensContext):
        return self.visitChildren(ctx)

    def visitAssignment(self, ctx:PLC_Lab9_exprParser.AssignmentContext):
        return self.visitChildren(ctx)

    def visitAddSub(self, ctx:PLC_Lab9_exprParser.AddSubContext):
        return self.visitChildren(ctx)

    def visitId(self, ctx:PLC_Lab9_exprParser.IdContext):
        return self.visitChildren(ctx)

    def visitFloat(self, ctx:PLC_Lab9_exprParser.FloatContext):
        return self.visitChildren(ctx)

    def visitInt(self, ctx:PLC_Lab9_exprParser.IntContext):
        return self.visitChildren(ctx)

    def visitMulDivMod(self, ctx:PLC_Lab9_exprParser.MulDivModContext):
        return self.visitChildren(ctx)

    def visitPrimitiveType(self, ctx:PLC_Lab9_exprParser.PrimitiveTypeContext):
        dtype = ctx.type.text
        if dtype == "int":
            return "0"
        elif dtype == "float":
            return "0.0"
        else:
            return "None"


del PLC_Lab9_exprParser
