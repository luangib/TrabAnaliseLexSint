import dispositivos

# --- Suposicao de Estado (Variaveis nao inicializadas = 0) ---
umidade = 0

# --- Codigo Principal ---
temperatura = 40
if temperatura > 30:
    dispositivos.ligar('ventilador')
    for dev in ['celular', 'monitor']:
        dispositivos.alerta(dev, 'Temperatura em', temperatura)
    if umidade < 40:
        dispositivos.alerta('celular', 'Ar seco detectado')
