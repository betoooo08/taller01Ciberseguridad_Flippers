# Cifrado Cesar - Flippers

Programa que permite **cifrar y descifrar** texto usando el algoritmo de
cifrado Cesar, permitiendo escoger la llave numerica (desplazamiento) a
usar. El programa se queda en un menu hasta que el usuario decide salir

## Como funciona

El cifrado Cesar desplaza cada letra del alfabeto un numero fijo de
posiciones (la *llave*). Por ejemplo, con llave `3`, la `A` se convierte
en `D`, la `B` en `E`, y asi sucesivamente, volviendo al inicio del
alfabeto cuando se llega al final

- Se preservan mayusculas y minusculas
- Numeros, espacios y signos de puntuacion no se modifican
- Descifrar es aplicar el desplazamiento inverso a la llave ingresada

## Requisitos

- Python 3.8 o superior

## Como ejecutarlo

```bash
python main.py
```

El programa muestra un menu con estas opciones:

```
Programa de cifrado Cesar
1. Cifrar texto
2. Descifrar texto
3. Ver el historial de la sesion
4. Salir
```

1. **Cifrar / Descifrar**: pide el texto y la llave numerica, y muestra
   el resultado
2. **Ver historial**: muestra todas las operaciones (cifrados y
   descifrados) realizadas durante la sesion actual
3. **Salir**: termina el programa

El menu se repite despues de cada operacion, para poder hacer varias
pruebas seguidas sin tener que volver a ejecutar el programa.

### Ejemplo de uso

```
Programa de cifrado Cesar
1. Cifrar texto
2. Descifrar texto
3. Ver el historial de la sesion
4. Salir
Elija una opcion: 1
Ingresa el texto: Hola Mundo
Ingrese la llave numerica: 3

Operacion realizada: CIFRADO
Texto original: Hola Mundo
Llave usada: 3
Resultado: Krod Pxqgr
```

## Pruebas realizadas
 
Ver la carpeta [`evidencias/`](./evidencias) para las 5 pruebas
documentadas con su respectiva captura de pantalla.
 
| # | Texto original | Llave | Modo | Resultado | Evidencia |
|---|---|---|---|---|---|
| 1 | Hola, como estas? | 3 | Cifrar | Krod, frpr hvwdv? | [ver](./evidencias/evidencia1.png) |
| 2 | Krod, frpr hvwdv? | 3 | Descifrar | Hola, como estas? | [ver](./evidencias/evidencia2.png) |
| 3 | Flippers | 13 | Cifrar | Syvccref | [ver](./evidencias/evidencia3.png) |
| 4 | Alberto Cervantes | 8 | Cifrar | Itjmzbw Kmzdivbma | [ver](./evidencias/evidencia4.png) |
| 5 | Taller 1 Ciberseguridad | 25 | Cifrar | Szkkdq 1 Bhadqrdftqhczc | [ver](./evidencias/evidencia5.png) |

## Autor

[Flippers Group] - Taller 1, SI3006, Universidad EAFIT