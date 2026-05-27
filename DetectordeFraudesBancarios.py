# DETECTOR DE FRAUDES BANCARIOS

# 1. NUESTROS DATOS (Conceptos de transferencias recientes)

transferencias = [
    "Pago de la colegiatura del mes de mayo",
    "Transferencia a mi hermano por la cena de ayer",
    "Pago de servicios de internet",
    "Compra de sustancias sospechosas",
    "Transferencia para vacaciones familiares",
    "Venta de productos ilegales",
    "Pago de renta del departamento",
    "Compra de tarjetas clonadas",
    "Envío de dinero a un amigo",
    "Pago del gimnasio mensual",
    "Deposito para colegiatura escolar"
]

# 2. NUESTRO MODELO (Palabras de alerta del sistema financiero)

alertas_fraude = [
    "ilegal",
    "prohibidos",
    "sustancias",
    "clonación",
    "falsificados",
    "lavado",
    "dinero",
    "fraude",
    "tarjetas",
    "sospechosa"
]

def modelo_ia_banco(concepto):
    concepto_minuscula = concepto.lower()

    # El modelo analiza si la transacción es segura o de riesgo
    for palabra in alertas_fraude:
        if palabra in concepto_minuscula:
            return "ALERTA (Posible Fraude / Cuenta Congelada)"  # Predicción 1

    return "CONTACTADO (Transacción Exitosa)"  # Predicción 2

# 3. EVALUACIÓN Y PREDICCIÓN

print("--- DETECTOR DE FRAUDES BANCARIOS ---")

for i, concepto in enumerate(transferencias, 1):
    prediccion = modelo_ia_banco(concepto)
    print(f"Transacción {i}: '{concepto}' -> RESULTADO: {prediccion}")
