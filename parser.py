import ply.yacc as yacc
from lexer import tokens
from ast_nodes import *



# ---------------- PRECEDENCE ----------------

precedence = (
    ('left', 'EQ', 'NE'),
    ('left', 'LT', 'GT', 'LE', 'GE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'MUL', 'DIV'),
)

# ---------------- PROGRAM ----------------

def p_program(p):
    '''
    program : statements
    '''
    p[0] = p[1]

# ---------------- STATEMENTS ----------------

def p_statements_multiple(p):
    '''
    statements : statements statement
    '''
    p[0] = p[1] + [p[2]]

def p_statements_single(p):
    '''
    statements : statement
    '''
    p[0] = [p[1]]

# ---------------- LET ----------------

def p_statement_let(p):
    '''
    statement : LET ID ASSIGN expression SEMICOLON
    '''
    p[0] = LetNode(p[2], p[4])

def p_statement_assign(p):
    '''
    statement : ID ASSIGN expression SEMICOLON
    '''
    p[0] = AssignNode(p[1], p[3])

def p_statement_if(p):
    '''
    statement : IF LPAREN expression RPAREN LBRACE statements RBRACE
    '''
    p[0] = IfNode(p[3], p[6])

def p_statement_while(p):
    '''
    statement : WHILE LPAREN expression RPAREN LBRACE statements RBRACE
    '''
    p[0] = WhileNode(p[3], p[6])


# ---------------- PRINT ----------------

def p_statement_print(p):
    '''
    statement : PRINT LPAREN expression RPAREN SEMICOLON
    '''
    p[0] = PrintNode(p[3])

# ---------------- EXPRESSIONS ----------------

def p_expression_binop(p):
    '''
    expression : expression PLUS expression
               | expression MINUS expression
               | expression MUL expression
               | expression DIV expression
               | expression LT expression
               | expression GT expression
               | expression LE expression
               | expression GE expression
               | expression EQ expression
               | expression NE expression
    '''

    p[0] = BinaryOpNode(
        p[1],
        p[2],
        p[3]
    )

# ---------------- NUMBER ----------------

def p_expression_number(p):
    '''
    expression : NUMBER
    '''
    p[0] = NumberNode(p[1])

# ---------------- VARIABLE ----------------

def p_expression_variable(p):
    '''
    expression : ID
    '''
    p[0] = VariableNode(p[1])

# ---------------- GROUPING ----------------

def p_expression_group(p):
    '''
    expression : LPAREN expression RPAREN
    '''
    p[0] = p[2]

# ---------------- ERROR ----------------

def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}'")
    else:
        print("Syntax error at EOF")

parser = yacc.yacc()