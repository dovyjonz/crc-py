import ply.yacc as yacc

from lexer import token

# simple_course : simple_course ADJOIN COURSE_SUBJECT COURSE_NUMBER
#               | COURSE_SUBJECT COURSE_NUMBER

# range_course : COURSE_SUBJECT RANGE_START RANGE_END

# course : (course)
#        | range_course
#        | simple_course

# expression : (expression)
#            : course CONJUNCTION expression
#            : expression CONJUNCTION course
#            : course DISJUNCTION expression
#            : expression DISJUNCTION course
#            : course

