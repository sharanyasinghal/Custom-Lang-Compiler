import ply.lex as lex

# ---------------- TOKENS ----------------

tokens = (
    'LT',
    'GT',
    'LE',
    'GE',
    'EQ',
    'NE',

    'NUMBER',
    'ID',

    'PLUS',
    'MINUS',
    'MUL',
    'DIV',

    'ASSIGN',

    'LPAREN',
    'RPAREN',

    'LBRACE',
    'RBRACE',

    'SEMICOLON'
)

# ---------------- KEYWORDS ----------------

reserved = {
    'let': 'LET',
    'print': 'PRINT',
    'if': 'IF',
    'while': 'WHILE'
}

tokens = tokens + tuple(reserved.values())

# ---------------- SYMBOLS ----------------

t_PLUS = r'\+'
t_MINUS = r'-'
t_MUL = r'\*'
t_DIV = r'/'
t_LE = r'<='
t_GE = r'>='
t_EQ = r'=='
t_NE = r'!='

t_LT = r'<'
t_GT = r'>'

t_ASSIGN = r'='

t_LPAREN = r'\('
t_RPAREN = r'\)'

t_LBRACE = r'\{'
t_RBRACE = r'\}'

t_SEMICOLON = r';'

# ---------------- IDENTIFIERS ----------------

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'

    t.type = reserved.get(t.value, 'ID')
    return t

# ---------------- NUMBERS ----------------

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

# ---------------- IGNORE SPACES ----------------

t_ignore = ' \t'

# ---------------- NEWLINES ----------------

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# ---------------- ERROR ----------------

def t_error(t):
    print(f"Illegal character: {t.value[0]}")
    t.lexer.skip(1)

# ---------------- BUILD LEXER ----------------

lexer = lex.lex()