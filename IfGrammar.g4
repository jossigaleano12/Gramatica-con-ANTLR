grammar IfGrammar;

program
    : statement* EOF
    ;

statement
    : ifStatement
    | assignment
    ;

ifStatement
    : 'if' '(' condition ')' block ('else' block)?
    ;

block
    : '{' statement* '}'
    ;

condition
    : expression comparator expression
    ;

expression
    : ID
    | NUMBER
    ;

comparator
    : '==' 
    | '!=' 
    | '<' 
    | '>' 
    | '<=' 
    | '>='
    ;

assignment
    : ID '=' expression ';'
    ;

// --------- LÉXICO ---------

ID
    : [a-zA-Z_] [a-zA-Z_0-9]* 
    ;

NUMBER
    : [0-9]+
    ;

COMMENT
    : '//' ~[\r\n]* -> skip
    ;

WS
    : [ \t\r\n]+ -> skip
    ;