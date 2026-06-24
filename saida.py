import dispositivos

# --- Suposicao de Estado (Variaveis nao inicializadas = 0) ---

# --- Codigo Principal ---
temperatura = 40
potencia = 90
if temperatura > 30:
    dispositivos.ligar('ventilador')
