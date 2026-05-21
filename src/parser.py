#!/usr/bin/env python3
from dataclasses import dataclass
from enum import Enum
import re
from lark import Lark, Transformer, Token


whitespace_p = re.compile(r'\s+')
GRAMMAR_FILE_PATH = r"grammar/Expr.g4"

with open(GRAMMAR_FILE_PATH, "r") as file:
    grammar = file.read()

parser = Lark(grammar, start="expression")

# deps = 'MATH 162 AND PHYS 162 AND ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'
# deps = 'Subject "HST" BETWEEN 101 and 199 OR HST 100 History of Kazakhstan (172) (B- and above)'
# deps = 'CSCI 235 Programming Languages (638) (C- and above) OR ECON 318 Applied Econometrics (6078) (C- and above) OR CSCI 344 Data Mining and Decision Support (1916) (C- and above) OR PETE 410 Introduction to Data Science and Machine Learning (8128) (C- and above) OR CSCI 447 Machine Learning: Theory and Practice (4828) (C- and above) OR (HST 440/REL 440 AND PHIL 101 AND Subject "HST" BETWEEN 100 and 199)'
# deps = 'Subject "HST" BETWEEN 100 and 499 (638) (C- and above) OR Subject "ANT" BETWEEN 100 and 499 OR Subject "SOC" BETWEEN 100 and 499 OR ANT 302/REL 301 (B+ and above)'
deps = 'Subject "HST" BETWEEN 100 and 499 (638) (C- and above) OR Subject "ANT" BETWEEN 100 and 499 OR ANT 302/REL 301 (B+ and above) OR Subject "MATH" BETWEEN 100 and 499 OR ANT 302/REL 301 (B+ and above)'

# print("-" * 10)
# print(f"Parsing course dependencies: \"{deps}\"")
# print("-" * 10)

# deps = '''
# (Subject "ANT" BETWEEN 100 and 199
# AND Subject "ANT" BETWEEN 200 and
# 299) OR (Subject "ANT" BETWEEN 100
# and 199 AND Subject "ANT" BETWEEN
# 200 and 299)'''


class GradeLetter(Enum):
    UNKNOWN = -1
    A = 95
    A_MINUS = 90
    B_PLUS = 85
    B = 80
    B_MINUS = 75
    C_PLUS = 70
    C = 65
    C_MINUS = 60
    D_PLUS = 55
    D = 50
    F = 0

class AnsiEscapeCode:
    RESET = 0

    ITALIC = 3

    FOREGROUND_GREEN = 32
    FOREGROUND_YELLOW = 33
    FOREGROUND_BLUE = 34
    FOREGROUND_MAGENTA = 35
    FOREGROUND_CYAN = 36


    FOREGROUND_BRIGHT_RED = 91
    FOREGROUND_BRIGHT_BLUE = 94
    FOREGROUND_BRIGHT_MAGENTA = 95



def ansi_str(code: AnsiEscapeCode, *args: list[AnsiEscapeCode]):
    ret = f"\x1b[{code}m"
    for i in args:
        ret += f"\x1b[{i}m"

    return ret

@dataclass
class Grade:
    letter: GradeLetter

    def plusify(self):
        match self.letter:
            case GradeLetter.B:
                self.letter = GradeLetter.B_PLUS
            case GradeLetter.C:
                self.letter = GradeLetter.C_PLUS
            case GradeLetter.D:
                self.letter = GradeLetter.D_PLUS

    def minusify(self):
        match self.letter:
            case GradeLetter.A:
                self.letter = GradeLetter.A_MINUS
            case GradeLetter.B:
                self.letter = GradeLetter.B_MINUS
            case GradeLetter.C:
                self.letter = GradeLetter.C_MINUS
            case GradeLetter.D:
                self.letter = GradeLetter.D_MINUS



@dataclass
class AtomicCourse:
    subject: str
    code: str

    def __hash__(self):
        hashstr = self.subject + "," + self.code
        return hash(hashstr)

    def __repr__(self):
        ret = ansi_str(AnsiEscapeCode.RESET, AnsiEscapeCode.FOREGROUND_GREEN)
        ret += self.subject
        ret += " "
        ret += ansi_str(AnsiEscapeCode.FOREGROUND_YELLOW)
        ret += self.code
        ret += ansi_str(AnsiEscapeCode.RESET)
        return ret

@dataclass
class RangeCourse:
    subject: str
    start: int
    end: int

    def __hash__(self):
        hashstr = self.subject + "," + str(self.start) + "," + str(self.end)
        return hash(hashstr)

    def __repr__(self):
        ret = ansi_str(AnsiEscapeCode.RESET, AnsiEscapeCode.FOREGROUND_GREEN)
        ret += self.subject

        ret += " "

        ret += ansi_str(AnsiEscapeCode.FOREGROUND_BLUE)
        ret += str(self.start)

        ret += ansi_str(AnsiEscapeCode.FOREGROUND_MAGENTA)
        ret += "-"

        ret += ansi_str(AnsiEscapeCode.FOREGROUND_BLUE)
        ret += str(self.end)

        ret += ansi_str(AnsiEscapeCode.RESET)
        return ret

@dataclass
class AdjoinCourse:
    courses: set[AtomicCourse]

    def append(self, course: AtomicCourse) -> None:
        self.courses.add(course)

    def add(self, courses: set[AtomicCourse]) -> None:
        self.courses.update(courses)

    def merge(self, adjoin_course: AdjoinCourse) -> None:
        self.add(adjoin_course.courses)

    def __repr__(self):
        ret = ""
        for course in self.courses:
            ret += str(course)
            ret += "/"
        return ret[:-1]


@dataclass
class Course:
    course: RangeCourse | AdjoinCourse

    def __repr__(self) -> str:
        return repr(self.course)


@dataclass
class CourseConjunction:
    left: Course
    right: Course

    def __repr__(self) -> str:
        ret = ansi_str(AnsiEscapeCode.RESET)
        ret += "("
        ret += str(self.left)
        ret += " "
        ret += ansi_str(AnsiEscapeCode.ITALIC, AnsiEscapeCode.FOREGROUND_BRIGHT_RED)
        ret += "AND"
        ret += ansi_str(AnsiEscapeCode.RESET)
        ret += " "
        ret += str(self.right)
        ret += ")"

        return ret


@dataclass
class CourseDisjunction:
    left: Course
    right: Course

    def __repr__(self) -> str:
        ret = ansi_str(AnsiEscapeCode.RESET)
        ret += "("
        ret += str(self.left)
        ret += " "
        ret += ansi_str(AnsiEscapeCode.ITALIC, AnsiEscapeCode.FOREGROUND_BRIGHT_MAGENTA)
        ret += "OR"
        ret += ansi_str(AnsiEscapeCode.RESET)
        ret += " "
        ret += str(self.right)
        ret += ")"

        return ret




class CourseTransformer(Transformer):
    def grade(self, grade_tokens):
        print(f"grade: {grade_tokens}")

        letter: GradeLetter = -1

        match grade_tokens[0]:
            case Token("LETTER", "A"):
                letter = GradeLetter.A
            case Token("LETTER", "B"):
                letter = GradeLetter.B
            case Token("LETTER", "C"):
                letter = GradeLetter.C
            case Token("LETTER", "D"):
                letter = GradeLetter.D
            case Token("LETTER", "F"):
                letter = GradeLetter.F
            case _:
                return None

        grade = Grade(letter)

        match grade_tokens[1]:
            case Token("SIGN", "+"):
                grade.plusify()

            case Token("SIGN", "-"):
                grade.minusify()
        return grade

    def atomic_course(self, course):
        # print(f"atomic_course: {course}")
        match course:
            case [Token('COURSE_SUBJECT', subject), Token('COURSE_NUMBER', number)]:
                return AtomicCourse(subject, number)
            case _:
                raise RuntimeError(f"Failed to match atomic_course: {course}")

    def range_course(self, course):
        # print(f"range_course: {course}")
        range_course = RangeCourse("", 0, 0)

        match course:
            case [Token('COURSE_SUBJECT', subject), Token('RANGE_START', start), Token('RANGE_END', end)]:
                start_int = int(whitespace_p.split(start)[-1])
                end_int = int(whitespace_p.split(end)[-1])
                range_course = RangeCourse(subject, start_int, end_int)
            case _:
                raise RuntimeError(f"Failed to match range_course: {course}")

        print(f"range_course: {course} -> {range_course}")
        return range_course

    def simple_course(self, course) -> AdjoinCourse:
        adjoin_course = AdjoinCourse(set())

        match course:
            case [AtomicCourse(subj, code)] | AtomicCourse(subj, code):
                adjoin_course.append(AtomicCourse(subj, code))
            case [AdjoinCourse(courses)] | AdjoinCourse(courses):
                adjoin_course.add(courses)
            case [AtomicCourse(subj, code), *tail]:
                adjoin_course.append(course[0])
                adjoin_course.merge(self.simple_course(tail))
            case [AdjoinCourse(courses), *tail]:
                adjoin_course.add(courses)
                adjoin_course.merge(self.simple_course(tail))
            case _:
                raise RuntimeError(f"Failed to match simple_course: {course}")

        print(f"simple_course: {course} -> {adjoin_course}")
        return adjoin_course

    # TODO: Add grade handling
    def course(self, course_p: list[AdjoinCourse | Token]) -> Course:
        filtered_course = list(filter(lambda x: type(x) is not Grade, course_p))
        course = Course(filtered_course[0])

        print(f"\ncourse: \n {course_p} \n ->\n {course}\n")
        return course

    def expression(self, expr):
        print(f"expression:\n {expr}")
        print(" ->\n ", end="")

        match expr:
            case [singleton]:
                print(singleton, "\n")
                return singleton

            case [Course(_) as left_course, Token('DISJUNCTION', 'OR'), Course(_) as right_course]:
                course_disjunction = CourseDisjunction(left_course, right_course)
                print(course_disjunction, "\n")
                return course_disjunction
            case [CourseDisjunction(_, _) as disjunction, Token('DISJUNCTION', 'OR'), Course(_) as course] | [CourseDisjunction(_, _) as disjunction, Token('DISJUNCTION', 'OR'), CourseConjunction(_, _) as course] :
                course_disjunction = CourseDisjunction(disjunction, course)
                print(course_disjunction, "\n")
                return course_disjunction
            case [CourseConjunction(_, _) as conjunction, Token('DISJUNCTION', 'OR'), Course(_) as course] :
                course_disjunction = CourseDisjunction(conjunction, course)
                print(course_disjunction, "\n")
                return course_disjunction

            case [Course(_) as left_course, Token('CONJUNCTION', _), Course(_) as right_course] | [Course(_) as left_course, Token('CONJUNCTION', _), CourseDisjunction(_, _) as right_course] | [CourseDisjunction(_, _) as left_course, Token('CONJUNCTION', _), CourseDisjunction(_, _) as right_course]:
                course_conjunction = CourseConjunction(left_course, right_course)
                print(course_conjunction, "\n")
                return course_conjunction
            case [CourseConjunction(_, _) as conjunction, Token('CONJUNCTION', _), Course(_) as course] | [CourseConjunction(_, _) as conjunction, Token('CONJUNCTION', _), CourseConjunction(_, _) as course] | [Course(_) as conjunction, Token('CONJUNCTION', _), CourseConjunction(_, _) as course]:
                course_conjunction = CourseConjunction(conjunction, course)
                print(course_conjunction, "\n")
                return course_conjunction
            case _:
                print(expr, "(noop)", "\n")
                return expr


def main() -> None:
    tree = parser.parse(deps)
    print(tree.pretty(" "))

    transformer = CourseTransformer()
    transformer.transform(tree)
    print(f"Initial deps: {deps}")


if __name__ == "__main__":
    main()
