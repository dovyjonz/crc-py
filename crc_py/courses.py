from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

from .ansi import AnsiEscapeCode, ansi_str

class GradeLetter(Enum):
    UNKNOWN = -1

    P = 100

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
    D_MINUS = 45
    F = 0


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

    def _code(self) -> str:
        return f"{self.subject} {self.code}"

    def __hash__(self) -> int:
        hashstr = self.subject + "," + self.code
        return hash(hashstr)

    def __repr__(self) -> str:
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

    def _code(self) -> str:
        return f"{self.subject} {self.start}-{self.end}"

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

    def _code(self) -> str:
        course_list = list(map(lambda x: x._code(), self.courses))
        course_list.sort()

        ret = ""
        for course in course_list:
            ret += course
            ret += "/"
        return ret[:-1]

    def __repr__(self) -> str:
        course_list = list(map(lambda x: x._code(), self.courses))
        course_list.sort()

        ret = ""
        for course in course_list:
            ret += course
            ret += "/"
        return ret[:-1]



@dataclass
class Course:
    course: RangeCourse | AdjoinCourse


    @staticmethod
    def new_atomic(subject: str, code: str) -> Course:
        atomic_course = AtomicCourse(subject, code)
        return Course(AdjoinCourse({atomic_course}))

    def code(self) -> str:
        return self.course._code()

    def __repr__(self) -> str:
        return repr(self.course)


@dataclass
class CourseConjunction:
    left: Course | CourseConjunction | CourseDisjunction
    right: Course | CourseConjunction | CourseDisjunction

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
    left: Course | CourseConjunction | CourseDisjunction
    right: Course | CourseConjunction | CourseDisjunction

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



