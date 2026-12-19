%import common.WS
%import common.ESCAPED_STRING


expression : expression CONJUNCTION expression
        | expression DISJUNCTION expression
        | "(" expression ")"
        | course

// course_conjunction : course_conjunction CONJUNCTION course  
//                    | course CONJUNCTION course
//
// course_disjunction : course_disjunction DISJUNCTION course
//                    | course DISJUNCTION course


course: (range_course | simple_course) COURSE_NAME* COURSE_ID? grade?

simple_course : atomic_course "/" simple_course
            | atomic_course

range_course : "\"" COURSE_SUBJECT "\"" RANGE_START RANGE_END
            | "'" COURSE_SUBJECT "'" RANGE_START RANGE_END
            | COURSE_SUBJECT RANGE_START RANGE_END

atomic_course  : COURSE_SUBJECT COURSE_NUMBER

grade: "(" LETTER SIGN? (AND ABOVE)? ")" | "(" ("P" | "F") ")" 


COURSE_SUBJECT : /[A-Z][A-Z][A-Z][A-Z]?/
COURSE_NUMBER  : /[0-9][0-9][0-9][a-zA-Z]?/

COURSE_NAME : /([A-Za-z][a-z]*|\(([A-Za-z][a-z]* )*\)[,:–-]:?|&) */
COURSE_ID : "(" /[0-9]*/ ")"

// %ignore COURSE_NAME
// %ignore COURSE_ID
// %ignore GRADE
ANY: /any/i
SUBJECT : /[sS]ubject/
RANGE_START : /[\t\r\n ]*/ /BETWEEN/i /[\t\r\n ]*/ /[0-9][0-9][0-9]/ 
RANGE_END : /[\t\r\n ]*/ "and" /[\t\r\n ]*/ /[0-9][0-9][0-9]/


CONJUNCTION: "AND" 
DISJUNCTION: "OR"

LETTER: /[A-Z]/
SIGN: "+" | "-"

AND: "and"
ABOVE: "above"

// ALL: ("A".."Z" | "a".."z") /[a-z]*/
%ignore WS
%ignore SUBJECT
%ignore ANY
// %ignore COURSE_ID
// %ignore GRADE

