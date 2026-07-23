from antlr4 import *
from PLC_Lab9_exprParser import PLC_Lab9_exprParser
from PLC_Lab9_exprVisitor import PLC_Lab9_exprVisitor
from SymbolTable import SymbolTable
from Type import Type


class CodeGenerator(PLC_Lab9_exprVisitor):
    """
    Visitor that generates stack-based target code from the parse tree.
    Receives the type map and symbol table from TypeCheckingListener.
    Each visitor method returns a newline-separated string of instructions.
    """

    def __init__(self, types: dict, symbol_table: SymbolTable):
        self.types = types
        self.symbol_table = symbol_table

    def visit(self, tree):
        """Dispatch to the appropriate visitXxx method by class name."""
        class_name = type(tree).__name__
        # Strip "Context" suffix to get the rule name, e.g. "ProgramContext" -> "visitProgram"
        method_name = "visit" + class_name.replace("Context", "")
        method = getattr(self, method_name, None)
        if method:
            return method(tree)
        return self.visitChildren(tree)

    def _suffix(self, t: Type) -> str:
        return "I" if t == Type.INT else "F"

    def visitProgram(self, ctx: PLC_Lab9_exprParser.ProgramContext):
        parts = []
        for stmt in ctx.statement():
            code = self.visit(stmt)
            if code:
                parts.append(code)
        return "\n".join(parts)

    def visitDeclaration(self, ctx: PLC_Lab9_exprParser.DeclarationContext):
        type_token = ctx.primitiveType().type_
        var_type = Type.INT if type_token.type == PLC_Lab9_exprParser.INT_KEYWORD else Type.FLOAT
        suffix = self._suffix(var_type)
        init_val = "0" if var_type == Type.INT else "0"
        lines = []
        for id_token in ctx.IDENTIFIER():
            name = id_token.getText()
            lines.append(f"PUSH {suffix} {init_val}")
            lines.append(f"SAVE {suffix} {name}")
        return "\n".join(lines)

    def visitPrintExpr(self, ctx: PLC_Lab9_exprParser.PrintExprContext):
        expr_code = self.visit(ctx.expr())
        expr_type = self.types[ctx.expr()]
        return f"{expr_code}\nPRINT {self._suffix(expr_type)}"

    def visitParens(self, ctx: PLC_Lab9_exprParser.ParensContext):
        return self.visit(ctx.expr())

    def visitInt(self, ctx: PLC_Lab9_exprParser.IntContext):
        return f"PUSH I {ctx.INT().getText()}"

    def visitFloat(self, ctx: PLC_Lab9_exprParser.FloatContext):
        return f"PUSH F {ctx.FLOAT().getText()}"

    def visitId(self, ctx: PLC_Lab9_exprParser.IdContext):
        return f"LOAD {ctx.IDENTIFIER().getText()}"

    def visitAssignment(self, ctx: PLC_Lab9_exprParser.AssignmentContext):
        name = ctx.IDENTIFIER().getText()
        # Variable type determines the SAVE suffix (may cast expression value)
        var_type = self.types[ctx]  # TypeCheckingListener sets this to var_type
        suffix = self._suffix(var_type)
        expr_code = self.visit(ctx.expr())
        return f"{expr_code}\nSAVE {suffix} {name}\nLOAD {name}"

    def visitAddSub(self, ctx: PLC_Lab9_exprParser.AddSubContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op = "ADD" if ctx.op.type == PLC_Lab9_exprParser.ADD else "SUB"
        return f"{left}\n{right}\n{op}"

    def visitMulDivMod(self, ctx: PLC_Lab9_exprParser.MulDivModContext):
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op_map = {
            PLC_Lab9_exprParser.MUL: "MUL",
            PLC_Lab9_exprParser.DIV: "DIV",
            PLC_Lab9_exprParser.MOD: "MOD",
        }
        op = op_map[ctx.op.type]
        return f"{left}\n{right}\n{op}"
