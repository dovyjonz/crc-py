#!/usr/bin/env python3
from dataclasses import dataclass
import re
from lark import Lark, Transformer, Token

GRAMMAR_FILE_PATH=r"grammar/Expr.g4"

with open(GRAMMAR_FILE_PATH, "r") as file:
    grammar = file.read()

parser = Lark(grammar, start="expression")

# deps = 'MATH 162 AND PHYS 162 AND ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'
# deps = 'Subject "HST" BETWEEN 101 and 199 OR HST 100 History of Kazakhstan (172) (B- and above)'
# deps = 'CSCI 235 Programming Languages (638) (C- and above) OR ECON 318 Applied Econometrics (6078) (C- and above) OR CSCI 344 Data Mining and Decision Support (1916) (C- and above) OR PETE 410 Introduction to Data Science and Machine Learning (8128) (C- and above) OR CSCI 447 Machine Learning: Theory and Practice (4828) (C- and above) OR (HST 440/REL 440 AND PHIL 101 AND Subject "HST" BETWEEN 100 and 199)'
deps = 'Subject "HST" BETWEEN 100 and 499 (638) (C- and above) OR Subject "ANT" BETWEEN 100 and 499 OR Subject "SOC" BETWEEN 100 and 499 OR ANT 302/REL 301 (B+ and above)'

# print("-" * 10)
# print(f"Parsing course dependencies: \"{deps}\"")
# print("-" * 10)

# deps = '''
# (Subject "ANT" BETWEEN 100 and 199
# AND Subject "ANT" BETWEEN 200 and
# 299) OR (Subject "ANT" BETWEEN 100
# and 199 AND Subject "ANT" BETWEEN
# 200 and 299)'''

tree = parser.parse(deps)
print(tree.pretty(" "))

@dataclass
class AtomicCourse:
    subject: str
    code: str

    def __hash__(self):
        hashstr = self.subject + "," + self.code
        return hash(hashstr)

    # def __str__(self):
    #     return f"{self.subject} {self.code}"

@dataclass
class RangeCourse:
    subject: str
    start: int
    end: int

    def __hash__(self):
        hashstr = self.subject + "," + str(self.start) + "," + str(self.end)
        return hash(hashstr)

    # def __str__(self):
    #     return f"{self.subject} {self.start}-{self.end}"

@dataclass
class AdjoinCourse:
    courses: set[AtomicCourse]

    def append(self, course: AtomicCourse) -> None:
        self.courses.add(course)
    
    def add(self, courses: set[AtomicCourse]) -> None:
        self.courses.update(courses)
    
    def merge(self, adjoin_course: AdjoinCourse) -> None:
        self.add(adjoin_course.courses)


class CourseTransformer(Transformer):
    def grade(self, grade_tokens):
        print(f"grade: {grade_tokens}")
        return grade_tokens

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
        whitespace_p = re.compile(r'\s+')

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
    def course(self, course_p:list[AdjoinCourse | Token]):
        return course_p


transformer = CourseTransformer()
transformer.transform(tree)
