grammar Expr;		
course_dependency : expression EOF ;
expression : course_conjunction ( CONJUNCTION | DISJUNCTION ) '(' expression ')'
     | '(' expression ')' ( CONJUNCTION | DISJUNCTION ) course_conjunction
     // | course_disjunction DISJUNCTION '(' expression ')'
     // | '(' expression ')' DISJUNCTION course_disjunction
     // | course_conjunction
     // | course_disjunction
     | expression ( CONJUNCTION | DISJUNCTION ) course
     | course
     ;


course_conjunction : course_conjunction CONJUNCTION course  
                   | course CONJUNCTION course
                   ;

course_disjunction : course_disjunction DISJUNCTION course
                   | course DISJUNCTION course
                   ;

course: simple_course | range_course ;

simple_course : simple_course ADJOIN atomic_course
             | atomic_course
             ;

range_course: '\'' COURSE_SUBJECT '\'' RANGE_START RANGE_END ;

atomic_course  : COURSE_SUBJECT COURSE_NUMBER ;

WHITESPACE : [\r\n ]+ -> skip ;
SUBJECT : 'Subject' -> skip ;
COURSE_SUBJECT : [A-Z][A-Z][A-Z][A-Z]? ; 
COURSE_NUMBER  : [0-9][0-9][0-9][a-zA-Z]? ;
RANGE_START : 'BETWEEN' [0-9][0-9][0-9] ;
RANGE_END : 'and' [0-9][0-9][0-9] ;
CONJUNCTION: 'AND' ;
DISJUNCTION: 'OR' ;
ADJOIN: '/' ;
