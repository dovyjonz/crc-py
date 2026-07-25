from parser import Parser, Course, CourseConjunction, CourseDisjunction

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


def show(code, sep, parser, deps):
    print(f"{code} {sep} {parser.transform(deps)}")


def main() -> None:
    grammar_filepath = r"grammar/Expr.g4"
    # deps = 'CSCI 235 OR ECON 318 OR CSCI 344 OR PETE 410 OR CSCI 447 OR (HST 440/REL 440 AND PHIL 101 AND Subject "HST" BETWEEN 100 and 199)'
    # deps = 'FRE 201 Intermediate French I (C- and above)'

    parser = Parser(filepath=grammar_filepath)
    # tree = parser.parse(deps)
    # print(tree.pretty(" "))

    # transformer = CourseTransformer()
    # transformer.transform(tree)
    
    # course_dep = parser.transform(deps)
    # print(course_dep)

    # path = possible_path(course_dependency)
    # print(path)
    # for pc in path:
    #     print(path)
    # print(f"Initial deps: {deps}")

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

    breakpoint()           
            # if coreqs is not None:
            #     show(code, "~>", parser, coreqs)

            # if antireqs is not None:
                # show(code, "!>", parser, antireqs)


if __name__ == "__main__":
    main()
