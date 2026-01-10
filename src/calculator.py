from antlr4 import StdinStream, ParseTreeWalker, CommonTokenStream
import sys

from parser.grammar.ExprLexer import ExprLexer
from parser.grammar.ExprParser import ExprParser
from parser.grammar.ExprListener import ExprListener
from parser.grammar.ExprVisitor import ExprVisitor

class CourseDependencyListener(ExprParser):
    def enterCourse_dependency(self, ctx):
        print("course_dependency: %s" % ctx.getText())

    def enterExpression(self, ctx):
        print("expression: %s" % ctx.getText())

    def enterEveryRule(self, ctx):
        pass

    def exitEveryRule(self, ctx):
        pass

    def visitTerminal(self, ctx):
        pass
    

def main():
    input_stream = StdinStream()
    
    lexer = ExprLexer(input_stream)
    token_stream = CommonTokenStream(lexer)

    listener = CourseDependencyListener(None)

    parser = ExprParser(token_stream)
    parser.addParseListener(listener)

    tree = parser.course_dependency()

    print(tree)

    if parser.getNumberOfSyntaxErrors() > 0:
        raise RuntimeError("Syntax error")

    # listener = CourseDependencyListener()
    ParseTreeWalker.DEFAULT.walk(listener, tree)
    # vinterp = ExprVisitor()
    # vinterp.visit(tree)

    # printer = CourseDependencyListener()
    # walker = ParseTreeWalker()
    # walker.walk(printer, tree)



if __name__ == "__main__":
    main()
