import ply.lex as lex

# 1. Palavras reservadas da linguagem ObsAct
reserved = {
    'dispositivo': 'DISPOSITIVO',
    'set': 'SET',
    'se': 'SE',
    'entao': 'ENTAO',
    'senao': 'SENAO',
    'ligar': 'LIGAR',
    'desligar': 'DESLIGAR',
    'verificar': 'VERIFICAR',
    'enviar': 'ENVIAR',
    'alerta': 'ALERTA',
    'para': 'PARA',
    'todos': 'TODOS',
    'True': 'BOOL',
    'False': 'BOOL'
}

# 2. Lista de Tokens (Aviso BOOL resolvido)
tokens = [
    'NUM',
    'NAMEDEVICE',
    'MSG',
    'MAIOR',
    'MENOR',
    'MAIOR_IGUAL',
    'MENOR_IGUAL',
    'IGUAL_LOGICO',
    'DIFERENTE',
    'ATRIBUICAO',
    'AND',
    'PONTO',
    'DOIS_PONTOS',
    'VIRGULA',
    'LBRACE',
    'RBRACE',
    'LPAREN',
    'RPAREN'
] + list(set(reserved.values()))

# 3. Regras de Expressões Regulares para tokens simples
t_MAIOR         = r'>'
t_MENOR         = r'<'
t_MAIOR_IGUAL   = r'>='
t_MENOR_IGUAL   = r'<='
t_IGUAL_LOGICO  = r'=='
t_DIFERENTE     = r'!='
t_ATRIBUICAO    = r'='
t_AND           = r'&&'
t_PONTO         = r'\.'
t_DOIS_PONTOS   = r':'
t_VIRGULA       = r','
t_LBRACE        = r'\{'
t_RBRACE        = r'\}'
t_LPAREN        = r'\('
t_RPAREN        = r'\)'

# Ignorar espaços, tabs e retornos de carro
t_ignore  = ' \t\r'

# 4. Regras complexas (com funções)
def t_NUM(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_MSG(t):
    r'"[^"]*"'
    t.value = t.value[1:-1] # Remove as aspas da string
    return t

def t_NAMEDEVICE(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    # Checa se é palavra reservada
    t.type = reserved.get(t.value, 'NAMEDEVICE') 
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Caractere ilegal '{t.value[0]}' na linha {t.lexer.lineno}")
    t.lexer.skip(1)

# Constrói o lexer
lexer = lex.lex()