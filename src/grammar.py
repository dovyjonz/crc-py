import ply.yacc as yacc

from lexer import token

# simple_course : simple_course ADJOIN COURSE_SUBJECT COURSE_NUMBER
#               | COURSE_SUBJECT COURSE_NUMBER

# range_course : COURSE_SUBJECT RANGE_START RANGE_END

# course : (course)
#        | range_course
#        | simple_course

# course_conjunction : course CONJUNCTION course_conjunction
#                    | course CONJUNCTION course

# course_disjunction : course DISJUNCTION course_disjunction
#                    | course DISJUNCTION course

# expression : (expression)
#            | course_conjunction CONJUNCTION (expression)
#            | (expression) DISJUNCTION course_disjunction
#            | course_disjunction DISJUNCTION (expression)
#            | (expression) CONJUNCTION course_conjunction
#            | course_conjunction
#            | course_disjunction
#            | course

