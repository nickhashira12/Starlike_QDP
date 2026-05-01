from client import StarlikeQDPClient

# 1. Credenciales de acceso (Simulación de llave Alpha)
API_KEY = "SLK-DEV-88492-ALPHA"

# 2. Inicialización del Sistema Starlike
try:
    print("--- STARLIKE INFRASTRUCTURE INITIALIZING ---")
    qdp = StarlikeQDPClient(api_key=API_KEY)
    
    # 3. Definición de Parámetros del Material
    # Buscamos un semiconductor de alta potencia para cargadores EV
    specs = {
        "bandgap_ev": 3.4,
        "thermal_conductivity_w_mk": 210.5,
        "dielectric_constant": 9.7
    }

    # 4. Llamada al Motor Predictivo (Inverse Design)
    print("Consultando Starlike Engine para predicción de estructura...")
    prediction = qdp.inverse_design(specs)

    # 5. Visualización de Resultados
    if "error" not in prediction:
        print("\n[PREDICCIÓN EXITOSA]")
        print(f"Estructura Sugerida: {prediction.get('molecular_formula', 'N/A')}")
        print(f"Probabilidad de Síntesis (SAS): {prediction.get('synthetic_accessibility_score', 0) * 100}%")
    else:
        print(f"\n[ALERTA DE SISTEMA]: {prediction['error']}")

except Exception as e:
    print(f"Falla crítica en el despliegue: {e}")