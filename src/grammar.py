import ply.yacc as yacc
import logging

import courses
import utils

from lexer import RequisiteLexer

tokens = RequisiteLexer.tokens

precedence = (
    ('left', 'ADJOIN'),
    ('left', 'CONJUNCTION'),
    ('left', 'DISJUNCTION'),
) 

# simple_course : simple_course ADJOIN COURSE_SUBJECT COURSE_NUMBER
#               | COURSE_SUBJECT COURSE_NUMBER

# range_course : COURSE_SUBJECT RANGE_START RANGE_END

# course : PAREN_OPEN course PAREN_CLOSE
#        | range_course
#        | simple_course

# course_conjunction : course CONJUNCTION course_conjunction
#                    | course CONJUNCTION course

# course_disjunction : course DISJUNCTION course_disjunction
#                    | course DISJUNCTION course

# expression : PAREN_OPEN expression PAREN_CLOSE
#            | course_conjunction CONJUNCTION PAREN_OPEN expression PAREN_CLOSE
#            | PAREN_OPEN expression PAREN_CLOSE DISJUNCTION course_disjunction
#            | course_disjunction DISJUNCTION PAREN_OPEN expression PAREN_CLOSE
#            | PAREN_OPEN expression PAREN_CLOSE CONJUNCTION course_conjunction
#            | course_conjunction
#            | course_disjunction
#            | course


def p_expression(p):
    '''expression : course_conjunction CONJUNCTION PAREN_OPEN expression PAREN_CLOSE
               | PAREN_OPEN expression PAREN_CLOSE CONJUNCTION course_conjunction
               | course_disjunction DISJUNCTION PAREN_OPEN expression PAREN_CLOSE
               | PAREN_OPEN expression PAREN_CLOSE DISJUNCTION course_disjunction
               | course_conjunction
               | course_disjunction
               | course'''
    # print(p)
    
    if len(p) == 2:
        p[0] = p[1]
    elif p[2] == "AND":
        p[0] = courses.CourseConjunction(p[1], p[4])

    elif p[1] == "(" and p[4] == "AND":
        p[0] = courses.CourseConjunction(p[2], p[5])

    elif p[2] == "OR":
        p[0] = courses.CourseDisjunction(p[1], p[4])

    elif p[1] == "(" and p[4] == "OR":
        p[0] = courses.CourseDisjunction(p[2], p[5])

    else:
        # p[0] = p[1]
        utils.show_p(p)
        raise RuntimeError("Unexpected branch in p_expression")


def p_atomic_course(p):
    '''atomic_course : COURSE_SUBJECT COURSE_NUMBER'''
    p[0] = courses.AtomicCourse(p[1], int(p[2].strip()))


def p_simple_course(p):
    '''simple_course : atomic_course ADJOIN simple_course
                     | atomic_course'''
    if len(p) == 2:
        p[0] = p[1]
    else:
        p[0] = courses.CourseAdjoin(p[1], p[2])

def p_range_course(p):
    '''range_course : COURSE_SUBJECT RANGE_START RANGE_END'''
    p[0] = courses.RangedCourse(p[1], p[2], p[3])

def p_course(p):
    '''course : range_course
           | simple_course'''
    # print(f"p_course: {p[0]}, {p[1]}")
    if p[1] == "(":
        p[0] = p[1]
    else:
        p[0] = p[1]

def p_course_conjunction(p):
    '''course_conjunction : course_conjunction CONJUNCTION course
                       | course CONJUNCTION course'''
    # p[0] = p[1] + " AND " + p[3]
    p[0] = courses.CourseConjunction(p[1], p[3])

def p_course_disjunction(p):
    '''course_disjunction : course_disjunction DISJUNCTION course
                       | course DISJUNCTION course'''
    # p[0] = p[1] + " OR " + p[3]
    p[0] = courses.CourseDisjunction(p[1], p[3])




def p_error(p):
    print("Syntax error in input! '%s'" % p)


# logging.basicConfig(
#     level = logging.DEBUG,
#     filename = "parselog.txt",
#     filemode = "w",
#     format = "%(filename)10s:%(lineno)4d:%(message)s"
# )
# log = logging.getLogger()
#
# lexer = RequisiteLexer()
# lexer.build(debug=True, debuglog=log)

# course_input = 'MATH 162 OR PHYS 162 OR ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'
# course_input = 'MATH 162 OR PHYS 162 OR ENG 101 OR (HST 440/REL 440 AND PHIL 101 OR Subject "HST" BETWEEN 100 and 199 )'
# course_input = 'MATH 162 OR ENG 101 OR OR HST 440 OR MATH 228'

# for token in lexer.tokenize(course_input):
#     print(token)

# parser = yacc.yacc(debug=True, debuglog=log)
#
# result = parser.parse(course_input, debug=log)
#
# print(result)
