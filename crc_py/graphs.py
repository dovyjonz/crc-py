from parser import Parser, Course, CourseConjunction, CourseDisjunction, AdjoinCourse, AtomicCourse
from typing import Tuple
import json

type CourseDependency = Course | CourseConjunction | CourseDisjunction


class AdjacencyList:
    hmap: dict[str, CourseDependency]

    def __init__(self, course_combinations: list[Tuple[Course, CourseDependency | None]] = []):
        self.hmap = dict()
        for entry, prereqs in course_combinations:
            self.add_entry_prereq(entry, prereqs)

    def add_entry_prereq(self, course: str, prerequisites: CourseDependency | None):
        self.hmap[course] = prerequisites

    def lookup(self, course: Course) -> CourseDependency | None:
        if course.code() in self.hmap:
            return self.hmap[course.code()]

        return None

    def __repr__(self) -> str:
        ret = "[AdjacencyList] {"
        for key in self.hmap:
            ret += f"  {key}: {self.hmap[key]}\n"

        ret += "}"
        return ret




def possible_path(expression: Course | CourseConjunction | CourseDisjunction) -> list[Course]:
    match expression:
        case Course(_) as course:
            yield [course]
        case CourseConjunction(left=left, right=right):
            lpath = possible_path(left)
            rpath = possible_path(right)
            for left in lpath:
                for right in rpath:
                    yield left + right

        case CourseDisjunction(left=left, right=right):
            yield from possible_path(left) 
            yield from possible_path(right)

def possible_paths(dependencies: AdjacencyList, course: Course) -> list[CourseDependency]:
    dep = dependencies.lookup(course)
    match dep:
        case None:
            yield []
        case Course(_):
            for path in possible_paths(dependencies, dep):
                yield [dep] + path
        case _:
            for course_deps in possible_path(dep):
                for crs in course_deps:
                    # breakpoint()
                    for path in possible_paths(dependencies, crs):
                        yield [crs] + path


def show(code, sep, parser, deps):
    print(f"{code} {sep} {parser.transform(deps)}")


def main() -> None:
    grammar_filepath = r"grammar/Expr.g4"
    # deps = 'CSCI 235 OR ECON 318 OR CSCI 344 OR PETE 410 OR CSCI 447 OR (HST 440/REL 440 AND PHIL 101 AND Subject "HST" BETWEEN 100 and 199)'
    # deps = 'FRE 201 Intermediate French I (C- and above)'

    parser = Parser(filepath=grammar_filepath)

    db = AdjacencyList()

    with open(r"courses/courses-nokaz.json", "r") as file:
        courses = json.load(file)
        for course in courses:
            code = course["code"]
            course_code = parser.transform(code)
            prepreqs = course["Prerequisites"]
            # coreqs = course["Corequisites"]
            # antireqs = course["Antirequisites"]
            if prepreqs is not None:
                # show(code, "->", parser, prepreqs)
                prereq = parser.transform(prepreqs)
                print(f"{code} -> {prereq}")
                db.add_entry_prereq(course_code.code(), prereq)
                print("possible_paths: ")
                for path in possible_path(prereq):
                    print(f"- {path}")
            else:
                db.add_entry_prereq(course_code.code(), None)

            # if coreqs is not None:
            #     show(code, "~>", parser, coreqs)

            # if antireqs is not None:
                # show(code, "!>
    course = Course(AdjoinCourse({AtomicCourse("MATH", "425")}))
    # breakpoint()
    for path in possible_paths(db, course):
        print(f"[Trans closure] {course}: {path}")


if __name__ == "__main__":
    main()
