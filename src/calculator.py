import sys
from dataclasses import dataclass
from enum import Enum

from antlr4 import StdinStream, ParseTreeWalker, CommonTokenStream

from parser.grammar.ExprLexer import ExprLexer
from parser.grammar.ExprParser import ExprParser
from parser.grammar.ExprListener import ExprListener
from parser.grammar.ExprVisitor import ExprVisitor


class Expression():
    _repr: str

    def __str__(self):
        return _repr

@dataclass
class CourseConjunction(Expression):
    base: Course
    conjunction: CourseConjunction | None


@dataclass
class CourseDisjunction(Expression):
    base: Course
    conjunction: CourseDisjunction | None

class Course(Expression):
    pass

class SimpleCourse(Course):
    base: SimpleCourse
    adjoin: SimpleCourse | None

@dataclass
class AtomicCourse(SimpleCourse):
    subject: str
    number: str

@dataclass
class RangeCourse(Course):
    subject: str
    range_start: int
    range_end: int


class NodeType(Enum):
    ATOMIC_COURSE = 1,
    RANGE_COURSE = 2,
    ADJOIN_COURSE = 3,
    COURSE_CONJUNCTION = 4,
    COURSE_DISJUNCTION = 5


class CourseDependencyVisitor(ExprVisitor):
    stack: list = []

    def visitAtomic_course(self, ctx: ExprParser.Atomic_courseContext):
        self.stack.append(AtomicCourse(str(ctx.COURSE_SUBJECT()), str(ctx.COURSE_NUMBER())))
        print("-" * 20)
        print(f"COURSE_SUBJECT: {ctx.COURSE_SUBJECT()}")
        print(f"COURSE_NUMBER: {ctx.COURSE_NUMBER()}")
        print("-" * 20)

    def visitRange_course(self, ctx: ExprParser.Range_courseContext):
        #
        subject = str(ctx.COURSE_SUBJECT())
        range_start = str(ctx.RANGE_START()).split(" ")[-1]
        range_end = str(ctx.RANGE_END()).split(" ")[-1]

        print("-" * 20)
        print(f"COURSE_SUBJECT: \"{subject}\"")
        print(f"RANGE_START: \"{range_start}\"")
        print(f"RANGE_END: \"{range_end}\"")
        print("-" * 20)

        self.stack.append(RangeCourse(subject, int(range_start), int(range_end)))

def main():
    input_stream = StdinStream()

    lexer = ExprLexer(input_stream)
    token_stream = CommonTokenStream(lexer)

    listener = CourseDependencyListener()

    parser = ExprParser(token_stream)
    # parser.addParseListener(listener)

    tree = parser.course_dependency()

    # print(tree.toStringTree())

    if parser.getNumberOfSyntaxErrors() > 0:
        raise RuntimeError("Syntax error")

    # listener = CourseDependencyListener()
    
    # ParseTreeWalker.DEFAULT.walk(listener, tree)

    vinterp = CourseDependencyVisitor()
    vinterp.visit(tree)
    print(vinterp.stack)

    # printer = CourseDependencyListener()
    # walker = ParseTreeWalker()
    # walker.walk(printer, tree)



if __name__ == "__main__":
    main()
