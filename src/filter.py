import re
from enum import Enum
from dataclasses import dataclass


paren_regex = r"\(|\)"
connective_regex = r"OR|AND"
course_subject_regex = r"[^A-Z]*[A-Z]{3,4}[^A-Z]"
course_number_regex = r'[0-9]{3}(\w|\.[0-9])?'
simple_course_regex = f"{course_subject_regex} ?{course_number_regex}"
range_course_regex = f'Subject * "?{course_subject_regex}"? * BETWEEN * {course_number_regex} * and {course_number_regex}'
adjoin_course_regex = f"{simple_course_regex}( */ *{simple_course_regex})*"
complete_course_regex = f"({range_course_regex}|{adjoin_course_regex})"
complete_regex = f"({connective_regex}|{paren_regex}|{complete_course_regex})"
complete_pattern = re.compile(complete_regex)
whitespace_pattern = re.compile(r"\s+")

def all_whitespace(char_list: str) -> bool:
    for char in char_list:
        if char != "" and char != " ":
            return False
    return True


def initial_filter(req: str) -> str:
    return ' '.join([match.group(0) for match in complete_pattern.finditer(req)])


def empty_paren_filter(req: str) -> str:
    stack = [] * len(req)
    intermed = [] * 64
    # pdb.set_trace()
    for ch in range(len(req)):
        match req[ch]:
            case ')':
                # breakpoint()
                while len(stack) != 0 and stack[-1] != '(':
                    if len(stack) == 0:
                        raise RuntimeError("Unmatched parentheses")
                    intermed.append(stack.pop())
                    # print(f"\nstack: {stack}")
                    # print(f"intermed: {intermed}")
                stack.pop()
                # print(f"\n\nintermed: {intermed}")
                if not all_whitespace(intermed):
                    intermed.reverse()
                    stack.append("(")
                    for char in intermed:
                        stack.append(char)
                    stack.append(")")
                # print(f"\nintermed: {intermed}\n\n")
                intermed.clear()
            case _ as char:
                # print(f"stack: {stack}\n")
                stack.append(char)

    return ''.join(stack)


def final_filter(req: str) -> str:
    filtered = empty_paren_filter(initial_filter(req))
    return whitespace_pattern.sub(" ", filtered)


class TokenType(Enum):
    UNKNOWN = 0x0
    WHITESPACE = 0x1

    PAREN_OPEN = 0x3
    PAREN_CLOSE = 0x4

    CONJUNCTION = 0x10
    DISJUNCTION = 0x11
    ADJOIN = 0x12

    COURSE_SUBJECT = 0x21
    COURSE_NUMBER = 0x22


@dataclass
class Token:
    type: TokenType
    body: str


class Tokenizer:
    filtered_input: str
    ws_pattern = re.compile(r"\s+")

    def __init__(self, reqs: str):
        self.filtered_input = final_filter(reqs)

reqs = 'MATH 162 Calculus II (170) (C- and above) AND PHYS 162 Physics II for Scientists and Engineers with Laboratory (173) (C- and above) AND ENG 101 Programming for Engineers (4517) (C- and above) OR (HST 440/REL 440 Religions in the Soviet and Post-Soviet Eras AND PHIL 101 Introduction to Philosophy (242) (C- and above) OR Subject "HST" BETWEEN 100 and 199)'

print(final_filter(reqs))
