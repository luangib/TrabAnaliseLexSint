import ply.yacc as yacc
import os
from lexer import tokens

# Resolução da ambiguidade do SE...ENTAO...SENAO
precedence = (
    ('right', 'SENAO'),
)

# Estruturas para rastrear as variáveis e cumprir a regra de Suposição de Estado
variaveis_declaradas = set()
variaveis_inicializadas = set()

# PROGRAM
def p_program(p):
    '''program : devices cmds'''
    codigo = "import dispositivos\n\n"
    codigo += "# --- Suposicao de Estado (Variaveis nao inicializadas = 0) ---\n"
    
    # Adiciona variável como 0 caso o programador não tenha dado 'set'
    for var in variaveis_declaradas:
        if var not in variaveis_inicializadas:
            codigo += f"{var} = 0\n"
            
    codigo += "\n# --- Codigo Principal ---\n"
    codigo += p[2]
    p[0] = codigo

# DEVICES
def p_devices(p):
    '''devices : device devices
               | device'''
    pass # Apenas mapeamos na regra device, não precisamos gerar string aqui.

# DEVICE
def p_device(p):
    '''device : DISPOSITIVO DOIS_PONTOS LBRACE NAMEDEVICE RBRACE
              | DISPOSITIVO DOIS_PONTOS LBRACE NAMEDEVICE VIRGULA NAMEDEVICE RBRACE'''
    if len(p) == 8:
        # p[6] é o nome da 'observation' (ex: temperatura, potencia)
        variaveis_declaradas.add(p[6]) 

# CMDS 
def p_cmds(p):
    '''cmds : cmd PONTO cmds
            | cmd PONTO
            | cmd'''
    if len(p) == 4:
        p[0] = p[1] + "\n" + p[3]
    elif len(p) == 3:
        p[0] = p[1] + "\n"
    else:
        p[0] = p[1] + "\n"

# CMD
def p_cmd(p):
    '''cmd : attrib
           | obsact
           | act'''
    p[0] = p[1]

# ATTRIB
def p_attrib(p):
    '''attrib : SET NAMEDEVICE ATRIBUICAO var
              | SET NAMEDEVICE ATRIBUICAO actexecute'''
    variaveis_inicializadas.add(p[2])
    p[0] = f"{p[2]} = {p[4]}"

# OBSACT
def p_obsact(p):
    '''obsact : SE obs ENTAO cmds
              | SE obs ENTAO cmds SENAO cmds'''
    # Garantir a indentação do Python dentro do bloco IF
    bloco_if = p[4].replace('\n', '\n    ')
    bloco_if = "    " + bloco_if.strip()

    if len(p) == 5:
        p[0] = f"if {p[2]}:\n{bloco_if}"
    else:
        bloco_senao = p[6].replace('\n', '\n    ')
        bloco_senao = "    " + bloco_senao.strip()
        p[0] = f"if {p[2]}:\n{bloco_if}\nelse:\n{bloco_senao}"

# OBS
def p_obs(p):
    '''obs : NAMEDEVICE oplogic var
           | NAMEDEVICE oplogic var AND obs'''
    if len(p) == 4:
        # Ex: temperatura > 30
        p[0] = f"{p[1]} {p[2]} {p[3]}"
    else:
        # Substitui && do ObsAct por and do Python
        p[0] = f"{p[1]} {p[2]} {p[3]} and {p[5]}"

# VAR
def p_var(p):
    '''var : NUM
           | BOOL'''
    p[0] = str(p[1])

# ACT
def p_act(p):
    '''act : actexecute
           | actalert'''
    p[0] = p[1]

# ACTEXECUTE
def p_actexecute(p):
    '''actexecute : action NAMEDEVICE
                  | action LPAREN NAMEDEVICE RPAREN'''
    if len(p) == 3:
        p[0] = f"dispositivos.{p[1]}('{p[2]}')"
    else:
        p[0] = f"dispositivos.{p[1]}('{p[3]}')"

# DEVICELIST
def p_devicelist(p):
    '''devicelist : NAMEDEVICE VIRGULA devicelist
                  | NAMEDEVICE'''
    if len(p) == 4:
        p[0] = f"'{p[1]}', " + p[3]
    else:
        p[0] = f"'{p[1]}'"

# ACTALERT
def p_actalert(p):
    '''actalert : ENVIAR ALERTA LPAREN MSG RPAREN NAMEDEVICE
                | ENVIAR ALERTA LPAREN MSG VIRGULA NAMEDEVICE RPAREN NAMEDEVICE
                | ENVIAR ALERTA LPAREN MSG RPAREN PARA TODOS DOIS_PONTOS devicelist
                | ENVIAR ALERTA LPAREN MSG VIRGULA NAMEDEVICE RPAREN PARA TODOS DOIS_PONTOS devicelist'''
    
    is_broadcast = ('todos' in p)

    if not is_broadcast:
        if len(p) == 7: # Sem variável
            p[0] = f"dispositivos.alerta('{p[6]}', '{p[4]}')"
        elif len(p) == 9: # Com variável
            p[0] = f"dispositivos.alerta('{p[8]}', '{p[4]}', {p[6]})"
    else:
        if len(p) == 10: # Broadcast sem variável, corrigido para 'in'
            p[0] = f"for dev in [{p[9]}]:\n    dispositivos.alerta(dev, '{p[4]}')"
        elif len(p) == 12: # Broadcast com variável, corrigido para 'in'
            p[0] = f"for dev in [{p[11]}]:\n    dispositivos.alerta(dev, '{p[4]}', {p[6]})"

# ACTION
def p_action(p):
    '''action : LIGAR
              | DESLIGAR
              | VERIFICAR'''
    # Traduz as ações para letras minúsculas (nome das nossas funções)
    p[0] = p[1].lower()

# OPLOGIC
def p_oplogic(p):
    '''oplogic : MAIOR
               | MENOR
               | MAIOR_IGUAL
               | MENOR_IGUAL
               | IGUAL_LOGICO
               | DIFERENTE'''
    p[0] = p[1]

# Tratamento de erros
def p_error(p):
    if p:
        print(f"Erro de sintaxe proximo ao token '{p.value}' (linha {p.lineno})")
    else:
        print("Erro de sintaxe no final do arquivo")

# Constrói o parser
parser = yacc.yacc()

# --- ÁREA DE TESTE DA FASE 5 ---
if __name__ == '__main__':
    data = '''
    dispositivo: {Termometro, temperatura}
    dispositivo: {higrometro, umidade}
    dispositivo: {ventilador}
    dispositivo: {celular}
    dispositivo: {monitor}
    
    set temperatura = 40.
    
    se temperatura > 30 entao
        ligar ventilador.
        enviar alerta ("Temperatura em", temperatura) para todos: celular, monitor.
    
    se umidade < 40 entao
        enviar alerta ("Ar seco detectado") celular.
    '''
    print("Iniciando Transpilacao (ObsAct -> Python)...\n")
    
    # Limpando os sets globais para garantir um teste limpo
    variaveis_declaradas.clear()
    variaveis_inicializadas.clear()
    
    codigo_python = parser.parse(data)
    
    if codigo_python:
        print("=== CODIGO GERADO COM SUCESSO ===")
        print(codigo_python)
        print("=================================\n")
        
        # Salva o código em um arquivo e o executa
        with open("saida.py", "w") as f:
            f.write(codigo_python)
            
        print("Executando o Target 'saida.py':\n")
        os.system("python saida.py")