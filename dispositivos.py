# dispositivos.py

def ligar(namedevice):
    print(f"{namedevice} ligado!")
    return 1

def desligar(namedevice):
    print(f"{namedevice} desligado!")
    return 0

def verificar(namedevice):
    # Simulando o estado de um dispositivo. 
    # Para o nosso transpiler, vamos retornar 1 (ligado) como padrão.
    print(f"{namedevice} está ligado.")
    return 1

def alerta(namedevice, msg, var=None):
    print(f"{namedevice} recebeu o alerta:")
    
    # Se o alerta incluir uma variável (observation), fazemos a concatenação
    if var is not None:
        print(f"{msg} {var}")
    else:
        print(f"{msg}")

# --- ÁREA DE TESTE DA FASE 4 ---
if __name__ == '__main__':
    print("=== Testando Ações Básicas ===")
    ligar("ventilador")
    desligar("lampada")
    verificar("Termometro")
    
    print("\n=== Testando Alertas ===")
    alerta("Celular", "Hora de acordar!")
    alerta("Monitor", "Temperatura medida esta em", 37)