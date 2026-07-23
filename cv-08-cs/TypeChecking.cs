using Antlr4.Runtime.Misc;
using Antlr4.Runtime.Tree;

namespace PLC_Lab8
{
    internal class TypeChecking : PLC_Lab8_exprBaseListener
    {
        ParseTreeProperty<Type> types = new ParseTreeProperty<Type>();

        public override void ExitParens([NotNull] PLC_Lab8_exprParser.ParensContext context)
        {
            types.Put(context, types.Get(context.expr()));
        }
    }
}