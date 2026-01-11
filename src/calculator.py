from antlr4 import StdinStream, ParseTreeWalker, CommonTokenStream
import sys

from parser.grammar.ExprLexer import ExprLexer
from parser.grammar.ExprParser import ExprParser
from parser.grammar.ExprListener import ExprListener
from parser.grammar.ExprVisitor import ExprVisitor


class CourseDependencyListener(ExprListener):

    def enterCourse_dependency(self, ctx:  ExprParser.Course_dependencyContext):
        print("entered course_dependency: %s" % ctx.getText())

    def exitCourse_dependency(self, ctx:  ExprParser.Course_dependencyContext):
        print("exited course_dependency: %s" % ctx.getText())

    def enterExpression(self, ctx:  ExprParser.Course_dependencyContext):
        print("entered expression: %s" % ctx.getText())

    def exitExpression(self, ctx: ExprParser.ExpressionContext):
        print("exited expression: %s" % ctx.getText())


    def enterCourse_conjunction(self, ctx: ExprParser.Course_conjunctionContext):
        print("entered conjunction %s" % ctx.getText())

    def exitCourse_conjunction(self, ctx: ExprParser.Course_conjunctionContext):
        print("exited course_conjunction %s" % ctx.getText())


# Enter a parse tree produced by ExprParser#course_disjunction.
    def enterCourse_disjunction(self, ctx: ExprParser.Course_disjunctionContext):
        print("entered course_disjunction:", ctx.getText())

# Exit a parse tree produced by ExprParser#course_disjunction.
    def exitCourse_disjunction(self, ctx: ExprParser.Course_disjunctionContext):
        print("exited course_disjunction:", ctx.getText())


# Enter a parse tree produced by ExprParser#course.
    def enterCourse(self, ctx: ExprParser.CourseContext):
        print("entered course:", ctx.getText())

# Exit a parse tree produced by ExprParser#course.
    def exitCourse(self, ctx: ExprParser.CourseContext):
        print("exited course:", ctx.getText())


# Enter a parse tree produced by ExprParser#simple_course.
    def enterSimple_course(self, ctx: ExprParser.Simple_courseContext):
        print("entered simple_course:", ctx.getText())

# Exit a parse tree produced by ExprParser#simple_course.
    def exitSimple_course(self, ctx: ExprParser.Simple_courseContext):
        print("exited simple_course:", ctx.getText())


# Enter a parse tree produced by ExprParser#atomic_course.
    def enterAtomic_course(self, ctx: ExprParser.Atomic_courseContext):
        print("entered atomic_course:", ctx.getText())

# Exit a parse tree produced by ExprParser#atomic_course.
    def exitAtomic_course(self, ctx: ExprParser.Atomic_courseContext):
        print("exited atomic_course:", ctx.getText())


# Enter a parse tree produced by ExprParser#range_course.
    def enterRange_course(self, ctx: ExprParser.Range_courseContext):
        print("entered range_course:", ctx.getText())

# Exit a parse tree produced by ExprParser#range_course.
    def exitRange_course(self, ctx: ExprParser.Range_courseContext):
        print("exited range_course:", ctx.getText())


    def enterEveryRule(self, ctx:  ExprParser.Course_dependencyContext):
        print("entered rule")

    def exitEveryRule(self, ctx:  ExprParser.Course_dependencyContext):
        print("exit rule")

    def visitTerminal(self, ctx:  ExprParser.Course_dependencyContext):
        print("visited terminal: %s" % ctx.getText())
    

def main():
    input_stream = StdinStream()

    lexer = ExprLexer(input_stream)
    token_stream = CommonTokenStream(lexer)

    listener = CourseDependencyListener()

    parser = ExprParser(token_stream)
    # parser.addParseListener(listener)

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
