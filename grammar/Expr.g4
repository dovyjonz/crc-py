grammar Expr;		
course_dependency : expression EOF ;
expression : expression 'AND' expression
        | expression 'OR' expression
     // | course_conjunction
     // | course_disjunction
     // | course CONJUNCTION '(' expression ')'
     // | course_conjunction CONJUNCTION '(' expression ')'
     // | '(' expression ')' CONJUNCTION course_conjunction
     // | course DISJUNCTION '(' expression ')'
     // | course_disjunction DISJUNCTION '(' expression ')'
     // | '(' expression ')' DISJUNCTION course_disjunction
     | '(' expression ')'
     | course
     ;


course_conjunction : course_conjunction CONJUNCTION course  
                   | course CONJUNCTION course
                   ;

course_disjunction : course_disjunction DISJUNCTION course
                   | course DISJUNCTION course
                   ;

course: range_course | simple_course ;

simple_course : simple_course '/' atomic_course
             | atomic_course
             ;

atomic_course  : COURSE_SUBJECT COURSE_NUMBER ;

range_course : '\'' COURSE_SUBJECT '\'' RANGE_START RANGE_END
            |  '"' COURSE_SUBJECT '"' RANGE_START RANGE_END 
            ;


CONJUNCTION: 'AND' ;
DISJUNCTION: 'OR' ;
RANGE_START : [\t\r\n ]* 'BETWEEN' [\t\r\n ]* [0-9][0-9][0-9] ;
RANGE_END : [\t\r\n ]* 'and' [\t\r\n ]* [0-9][0-9][0-9] ;
COURSE_SUBJECT : [A-Z][A-Z][A-Z][A-Z]? ; 
COURSE_NUMBER  : [0-9][0-9][0-9][a-zA-Z]? ;
SUBJECT : 'Subject' -> skip ;
WHITESPACE : [\t\r\n ]+ -> skip ;
