Hechos = {
    "Vehiculos": {
        "vehiculo_001": {
            "Sintomas": {
                "Motor": ["no_arranca", "humo_azul"],
                "Frenos": ["pedal_esponjoso"],
                "Electrico": ["bateria_cargada"]
            }
        },
        "vehiculo_002": {
            "Sintomas":{
                "Motor" : ["arranca","vapor"],
                "Frenos": ["pedal_esponjoso"],
                "Electrico": ["bateria_cargada"]
            }
        }
    }
}

## Funciones de unificación

def tiene_sintoma(x, y):
    """Verifica si vehículo x tiene síntoma y"""
    if x in Hechos["Vehiculos"]:
        for sistema, sintomas in Hechos["Vehiculos"][x]["Sintomas"].items():
            if y in sintomas:
                return True
    return False

def falla_sistema_encendido(x):
    if tiene_sintoma(x, "no_arranca") and tiene_sintoma(x, "bateria_cargada"):
        return True
    return False

def falla_quemando_aceite(x):
    if tiene_sintoma(x, "humo_azul"):
        return True
    return False

def falla_aire_frenos(x):
    if tiene_sintoma(x, "pedal_esponjoso"):
        return True
    return False

## Cláusulas Horn

diagnostico_completo = (
    falla_sistema_encendido, 
    falla_quemando_aceite, 
    falla_aire_frenos
)

## Resolución SLD

def resolver_consulta(vehiculo):
    """Aplica resolución SLD"""
    print(f"\nResolviendo consulta para {vehiculo}:")
    
    fallas = []
    
    # Paso 1: Verifica la falla del sistema de encendido
    print(f"Paso 1: ?- falla_sistema_encendido({vehiculo})")
    if falla_sistema_encendido(vehiculo):
        fallas.append("sistema_encendido")
        print("EXITO: falla_sistema_encendido = True")
    else:
        print("FALLO: falla_sistema_encendido = False")
    
    # Paso 2: Verifica la falla de la quema de aceite 
    print(f"Paso 2: ?- falla_quemando_aceite({vehiculo})")
    if falla_quemando_aceite(vehiculo):
        fallas.append("quemando_aceite")
        print("EXITO: falla_quemando_aceite = True")
    else:
        print("FALLO: falla_quemando_aceite = False")
    
    # Paso 3: Verifica la falla del sistema de frenos
    print(f"Paso 3: ?- falla_aire_frenos({vehiculo})")
    if falla_aire_frenos(vehiculo):
        fallas.append("aire_sistema_frenos")
        print("EXITO: falla_aire_frenos = True")
    else:
        print("FALLO: falla_aire_frenos = False")
    
    print(f"SUSTITUCIONES: Fallas = {fallas}")
    return fallas


# Ejecutar
if __name__ == "__main__":
    resultado1 = resolver_consulta("vehiculo_001")
    resultado2 = resolver_consulta("vehiculo_002")
    print(f"\nResultado final para el vehículo 001: {resultado1}")
    print(f"\nResultado final para el vehículo 002: {resultado2}")

    