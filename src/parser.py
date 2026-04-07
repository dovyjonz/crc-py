from dataclasses import dataclass
from lark import Lark, Transformer, Token

GRAMMAR_FILE_PATH=r"grammar/Expr.g4"

with open(GRAMMAR_FILE_PATH, "r") as file:
    grammar = file.read()

parser = Lark(grammar, start="expression")

# deps = 'MATH 162 AND PHYS 162 AND ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'
# deps = 'Subject "HST" BETWEEN 101 and 199 OR HST 100 History of Kazakhstan (172) (B- and above)'
deps = 'CSCI 235 Programming Languages (638) (C- and above) OR ECON 318 Applied Econometrics (6078) (C- and above) OR CSCI 344 Data Mining and Decision Support (1916) (C- and above) OR PETE 410 Introduction to Data Science and Machine Learning (8128) (C- and above) OR CSCI 447 Machine Learning: Theory and Practice (4828) (C- and above) OR (HST 440/REL 440 AND PHIL 101 AND Subject "HST" BETWEEN 100 and 199)'

# print("-" * 10)
# print(f"Parsing course dependencies: \"{deps}\"")
# print("-" * 10)

tree = parser.parse(deps)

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

    def append(self, course: AtomicCourse):
        self.courses.add(course)
    
    def add(self, courses: set[AtomicCourse]):
        self.courses.union(courses)



class CourseTransformer(Transformer):
    # TODO: Add grade handling
    def grade(self, grade_tokens):
        print(f"grade: {grade_tokens}")
        # return grade_tokens

    def atomic_course(self, course):
        # print(f"atomic_course: {course}")
        match course:
            case [Token('COURSE_SUBJECT', subject), Token('COURSE_NUMBER', number)]:
                return AtomicCourse(subject, number)
            case _:
                raise RuntimeError("Failed to match atomic_course")

    def range_course(self, course):
        # print(f"range_course: {course}")
        match course:
            case [Token('COURSE_SUBJECT', subject), Token('RANGE_START', start), Token('RANGE_END', end)]:
                return RangeCourse(subject, int(start.split(" ")[-1]), int(end.split(" ")[-1]))
            case _:
                raise RuntimeError("Failed to match atomic_course")
        return course

    def simple_course(self, course):
        adjoin_course = AdjoinCourse(set())
        match course:
            case [atomic_course]:
                adjoin_course.append(atomic_course)
                return adjoin_course

            case [atomic_course, [courses]]:
                adjoin_course.append(atomic_course)
                adjoin_course.add(simple_course(self, courses))
                return adjoin_course
            
        print(f"simple_course: {course}")
        return course

    def course(self, course_p):
        print(f"course: {course_p}")
        return course_p


transformer = CourseTransformer()
transformer.transform(tree)
