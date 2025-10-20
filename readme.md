# Práctica de Resolución SLD para Diagnóstico Automotriz

## Información del Equipo
- **Equipo:** Sistema Experto Automotriz
- **Integrante:** González Navarro Oscar Eduardo 22760560

## Descripción de la práctica
La práctica consiste en la programación de cláusulas HORN y la aplicación de
resolución SLD, todo usando hechos y reglas de nuestro proyecto.


## Base de Conocimiento

### Hechos específicos por vehículo

* Vehículo 001:

        sintoma(vehiculo_001, motor, no_arranca)

        sintoma(vehiculo_001, motor, humo_azul)

        sintoma(vehiculo_001, frenos, pedal_esponjoso)

        sintoma(vehiculo_001, electrico, bateria_cargada)

*  Vehículo 002:

        sintoma(vehiculo_002, motor, arranca)

        sintoma(vehiculo_002, motor, vapor)

        sintoma(vehiculo_002, frenos, pedal_esponjoso)

        sintoma(vehiculo_002, electrico, bateria_cargada)

### Hechos Instanciados
```python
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
            "Sintomas": {
                "Motor": ["arranca", "vapor"],
                "Frenos": ["pedal_esponjoso"],
                "Electrico": ["bateria_cargada"]
            }
        }
    }
}
```

### Reglas y Cláusulas de Horn

#### Funciones de Unificación

* tiene_sintoma(x, y)

* falla_sistema_encendido(x)

* falla_quemando_aceite(x)

* falla_aire_frenos(x)

#### Conjunto de Cláusulas

```python
diagnostico_completo = (
    falla_sistema_encendido, 
    falla_quemando_aceite, 
    falla_aire_frenos
)
```

### Proceso de resolución SLD

Algoritmo de Resolución

    1. Entrada: Consulta del usuario (diagnostico_completo(vehiculo))

    2. Selección: Procesa cada regla en secuencia (de izquierda a derecha)

    3. Unificación: Verifica condiciones mediante la función tiene_sintoma()

    4. Resolución: Aplica sustitución si las condiciones se cumplen

    5. Salida: Lista de fallas detectadas

### Resultados esperados

Vehículo 001

* Fallas detectadas: ['sistema_encendido', 'quemando_aceite' ,'aire_sistema_frenos']

Interpretación:

    - Falla en sistema de encendido (no arranca con batería cargada)

    - Consumo excesivo de aceite (humo azul)

    - Aire en sistema de frenos (pedal esponjoso)

Vehículo 002

* Fallas detectadas: ['aire_sistema_frenos']

Interpretación:

    - Solo presenta aire en sistema de frenos (pedal esponjoso)

    - No presenta problemas de encendido ni consumo de aceite.