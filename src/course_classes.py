from dataclasses import dataclass


@dataclass
class Course:
    subject: str

@dataclass
class RangeCourse(Course):
    start: int
    end: int


@dataclass
class AtomicCourse(Course):
    code: int


@dataclass
class AdjoinCourse():
    courses: list[AtomicCourse]


