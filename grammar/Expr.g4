grammar Expr;		
prog :	expr EOF ;
expr : '(' expr ')'
     | course
     ;

course: simple_course | range_course ;

simple_course : simple_course ADJOIN atomic_course
             | atomic_course
             ;

range_course: COURSE_SUBJECT RANGE_START RANGE_END ;

WHITESPACE : [\r\n ]+ -> skip;

atomic_course  : COURSE_SUBJECT COURSE_NUMBER ;
COURSE_SUBJECT : [A-Z][A-Z][A-Z][A-Z]? ; 
COURSE_NUMBER  : [0-9][0-9][0-9]([a-zA-Z]|.)? ;
RANGE_START : 'BETWEEN' [0-9][0-9][0-9] ;
RANGE_END : 'and' [0-9][0-9][0-9] ;
ADJOIN: '/';
