# Sistema Metro — Tarjetas de transporte

Modelo en Python de un sistema de tarjetas de transporte público, hecho para practicar programación orientada a objetos.

## Conceptos aplicados
- **Clase abstracta** (`TarjetaTransporte`, con `ABC` y `@abstractmethod`)
- **Herencia y polimorfismo:** cada tipo de tarjeta implementa su propia lógica de `pagar_pasaje`
- **Encapsulamiento:** el saldo es privado y solo se modifica con métodos
- **Excepciones personalizadas:** `MontoInvalidoError` y `SaldoInsuficienteError`

## Tipos de tarjeta
| Tarjeta | Comportamiento |
|---|---|
| `TarjetaEstandar` | Cobra el pasaje completo |
| `TarjetaEstudiante` | Cobra el 50 % del pasaje |
| `TarjetaPostpago` | Permite pagar usando saldo + deuda disponible |

## `SistemaMetro`
Registra tarjetas por código, las busca y calcula el saldo total acumulado.

## Ejemplo de uso
```python
metro = SistemaMetro()
tarjeta = TarjetaEstudiante("A1", "Juan", 5000, "Universidad de Medellín")
metro.registrar_tarjeta(tarjeta)

tarjeta.pagar_pasaje(3000)      # cobra 1500
tarjeta.recargar(2000)
print(tarjeta.obtener_saldo())  # 5500
```

## Tecnologías
Python 3
