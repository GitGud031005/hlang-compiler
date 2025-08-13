grammar HLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text.strip('"'));
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text.strip('"'));
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text);
    elif tk == self.STRINGLIT:
        result = super().emit();
        result.text = result.text[1:-1];
        return result; 
    else:
        return super().emit();
}

options{
	language=Python3;
}

// Parser ------------------------------------------------
// Program
program: globconstlist globfunclist EOF; // write for program rule here using vardecl and funcdecl
globconstlist: constdeclstmt globconsttail | ;
globconsttail: constdeclstmt globconsttail | ;
globfunclist: funcdecl globfunctail | ;
globfunctail: funcdecl globfunctail | ;


// Type System
types: primType | compoType;
compoType: arrayType | funcType;
primType: INTTYPE | FLOATTYPE | BOOLTYPE | STRINGTYPE | VOIDTYPE;
arrayType: LB multiDim SEMI_COLON INTLIT RB;
multiDim: arrayType | nonVoidType;
nonVoidType: INTTYPE | FLOATTYPE | BOOLTYPE | STRINGTYPE | arrayType;
funcType: LP typelist RP ARROW types;
typelist: types typetail | ;
typetail: COMMA types typetail | ;

// Expressions (lvl 1-9: from lowest)
exp: exp1;
// Lvl 1: Pipe
exp1: exp1 PIPE exp2 | exp2;
// Lvl 2: Or
exp2: exp2 OR exp3 | exp3;
// Lvl 3: And
exp3: exp3 AND exp4 | exp4;
// Lvl 4: Equality
exp4: exp4 equality exp5 | exp5;
equality: EQUAL | NOT_EQUAL;
// Lvl 5: Relational operators
exp5: exp5 relational exp6 | exp6;
relational: LESS_THAN | LESS_EQUAL | GREATER_THAN | GREATER_EQUAL;
// Lvl 6: Additive operators
exp6: exp6 additive exp7 | exp7;
additive: ADD | SUB;
// Lvl 7: Multiplicative operators
exp7: exp7 multiplicative exp8 | exp8;
multiplicative: MUL | DIV | MOD;
// Lvl 8: Unary NOT, negation, plus
exp8: unary exp8 | exp9; 
unary: NOT | ADD | SUB;
// Lvl 9: Function call, Array access, others
exp9: funcCall | arrAccess | literals | ID;

funcCall: callable LP arglist RP | callable LP arglist RP accessList;
callable: ID | INTTYPE | FLOATTYPE;
arglist: exp argTail | ;
argTail: COMMA exp argTail | ;
arrAccess: ID accessList | ID accessList LP arglist RP;
accessList: LB exp RB accessTail;
accessTail: LB exp RB accessTail | ;

// Literals
literals: prim_lit | arr_lit | paren_lit;
prim_lit: INTLIT | FLOATLIT | STRINGLIT | BOOLLIT;
arr_lit: LB arrElesList RB;
arrElesList: exp arrElesTail | arr_lit | ;
arrElesTail: COMMA exp arrElesTail | ;  
paren_lit: LP exp RP;

// Statements
stmt: expstmt | vardeclstmt | assignstmt | condistmt | loopstmt | controlstmt | blockstmt;
expstmt: exp SEMI_COLON;

vardeclstmt: LET ID typeanno ASSIGN exp SEMI_COLON;
typeanno: COLON nonVoidType | COLON arrayType | ;

constdeclstmt: CONST ID typeanno ASSIGN exp SEMI_COLON;

assignstmt: lvalue ASSIGN exp SEMI_COLON;
lvalue: ID | arrAccess;

condistmt: IF LP exp RP blockstmt elseIfList elseBlock;
elseIfList: ELSE IF LP exp RP blockstmt elseIfTail | ;
elseIfTail: ELSE IF LP exp RP blockstmt elseIfTail | ;
elseBlock: ELSE blockstmt | ;

loopstmt: while | for;
while: WHILE LP exp RP blockstmt;
for: FOR LP ID 'in' exp RP blockstmt;

controlstmt: break | continue | return;
break: BREAK SEMI_COLON;
continue: CONTINUE SEMI_COLON;
return: RETURN exp SEMI_COLON | RETURN SEMI_COLON;

blockstmt: LBE stmtlist RBE;
stmtlist: stmt stmttail | ;
stmttail: stmt stmttail | ;

// Functions
funcdecl: FUNC ID LP paramlist RP ARROW types blockstmt;
paramlist: param paramtail | ;
paramtail: COMMA param paramtail | ;
param: ID COLON nonVoidType;

// Lexer -------------------------------------------------------------------------------------------------------------------------
// Character Set
fragment ASCII_Letters: [a-zA-Z];
fragment ASCII_Digits: [0-9];

// Literals
INTLIT: ASCII_Digits+;
fragment Decpart: DOT ASCII_Digits*;
fragment Expart: [eE] [+-]? ASCII_Digits+;
FLOATLIT: INTLIT Decpart Expart?;

BOOLLIT: TRUE | FALSE;
fragment Esc_seq: '\\' [nrt"\\];

STRINGLIT: '"' (~["\\\u0080-\uFFFF] | Esc_seq)* '"';

// Keywords
BOOLTYPE: 'bool';
BREAK: 'break';
CONST: 'const';
CONTINUE: 'continue';
ELSE: 'else';
FALSE: 'false';
FLOATTYPE: 'float';
FOR: 'for';
FUNC: 'func';
IF: 'if';
INTTYPE: 'int';
LET: 'let';
RETURN: 'return';
STRINGTYPE: 'string';
TRUE: 'true';
VOIDTYPE: 'void';
WHILE: 'while';

// Identifiers
ID: (ASCII_Letters | '_') (ASCII_Letters | ASCII_Digits | '_')*;

// Operators
// Arithmetic operators:
ADD: '+';
SUB: '-';
MUL: '*';
DIV: '/';
MOD: '%';
// Relational operators:
EQUAL: '==';
NOT_EQUAL: '!=';
LESS_THAN: '<';
LESS_EQUAL: '<=';
GREATER_THAN: '>';
GREATER_EQUAL: '>=';
// Boolean operators:
AND: '&&';
OR: '||';
NOT: '!';
// Other operators:
ASSIGN: '=';
COLON: ':';
ARROW: '->';
PIPE: '>>';

// Separators
LP: '(';
RP: ')';
LB: '[';
RB: ']';
LBE: '{';
RBE: '}';
COMMA: ',';
SEMI_COLON: ';';
DOT: '.';

// Comments
LINE_CMT: '//' ~[\r\n]* ('\r\n' | '\r' | '\n')? -> skip;
BLOCK_CMT: '/*' (BLOCK_CMT | .)*? '*/' -> skip;
WS : [ \t\r\n]+ -> skip ; // skip spaces, tabs 

ERROR_CHAR: .;
ILLEGAL_ESCAPE: '"' (Esc_seq | ~["\\])* '\\' ~[nrt"\\];
UNCLOSE_STRING: '"' (Esc_seq | ~["\\\n])* ('\r\n' | '\n' | '\r' | EOF);