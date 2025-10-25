# Proyecto Final - Juego en Python
# Nombre: [Tu Nombre Completo]
# Juego: Sudoku
# Fecha: 25/10/2025
# Carrera: Ingeniería en Sistemas

import random
import copy

def crear_tablero_vacio():
    return [[0 for _ in range(9)] for _ in range(9)]

def es_movimiento_valido(tablero, fila, col, num):
    for x in range(9):
        if tablero[fila][x] == num:
            return False
    
    for x in range(9):
        if tablero[x][col] == num:
            return False
    
    inicio_fila = (fila // 3) * 3
    inicio_col = (col // 3) * 3
    
    for i in range(3):
        for j in range(3):
            if tablero[inicio_fila + i][inicio_col + j] == num:
                return False
    
    return True

def resolver_sudoku(tablero):
    for fila in range(9):
        for col in range(9):
            if tablero[fila][col] == 0:
                for num in range(1, 10):
                    if es_movimiento_valido(tablero, fila, col, num):
                        tablero[fila][col] = num
                        if resolver_sudoku(tablero):
                            return True
                        tablero[fila][col] = 0
                return False
    return True

def llenar_diagonal(tablero):
    for i in range(0, 9, 3):
        numeros = list(range(1, 10))
        random.shuffle(numeros)
        idx = 0
        for fila in range(i, i + 3):
            for col in range(i, i + 3):
                tablero[fila][col] = numeros[idx]
                idx += 1

def generar_tablero():
    tablero = crear_tablero_vacio()
    llenar_diagonal(tablero)
    resolver_sudoku(tablero)
    return tablero

def crear_puzzle(tablero_completo):
    puzzle = copy.deepcopy(tablero_completo)
    celdas_a_remover = random.randint(35, 40)
    removidas = 0
    
    while removidas < celdas_a_remover:
        fila = random.randint(0, 8)
        col = random.randint(0, 8)
        if puzzle[fila][col] != 0:
            puzzle[fila][col] = 0
            removidas += 1
    
    return puzzle

def inicializar_tablero():
    print("\nGenerando nuevo Sudoku (Nivel: Facil)...")
    completo = generar_tablero()
    solucion = copy.deepcopy(completo)
    juego = crear_puzzle(completo)
    inicial = copy.deepcopy(juego)
    print("Tablero generado!\n")
    return juego, solucion, inicial

def mostrar_tablero(tablero, inicial=None, errores=0):
    print("\n    " + "-" * 37)
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("    " + "-" * 37)
        fila_str = " " + str(i + 1) + " |"
        for j in range(9):
            if j % 3 == 0 and j != 0:
                fila_str += " |"
            if tablero[i][j] == 0:
                fila_str += "   "
            else:
                if inicial and inicial[i][j] == 0:
                    fila_str += f" {tablero[i][j]}*"
                else:
                    fila_str += f" {tablero[i][j]} "
        fila_str += " |"
        print(fila_str)
    print("    " + "-" * 37)
    print("      1  2  3   4  5  6   7  8  9")
    if inicial:
        print(f"\n    * = tus numeros | Errores: {errores}/3")

def mostrar_reglas():
    print("\n" + "=" * 60)
    print("                    REGLAS DEL SUDOKU")
    print("=" * 60)
    print("""
El Sudoku se juega en una cuadricula de 9x9.

OBJETIVO:
  Llenar todas las casillas con numeros del 1 al 9.

REGLAS:
  1. Cada FILA debe tener numeros del 1 al 9 sin repetir.
  2. Cada COLUMNA debe tener numeros del 1 al 9 sin repetir.
  3. Cada SUBCUADRICULA de 3x3 debe tener numeros del 1 al 9
     sin repetir.

NIVEL: FACIL (41-46 numeros iniciales)

COMO JUGAR:
  Ingresa fila-columna (ejemplo: 3-5) y luego el numero (1-9).
  Puedes borrar ingresando 0 como numero.
  Escribe 'salir' para volver al menu.
  
  IMPORTANTE: Solo tienes 3 oportunidades de equivocarte!
    """)
    print("=" * 60)

def validar_entrada_numero(mensaje):
    while True:
        try:
            valor = input(mensaje)
            if valor.strip() == "":
                print("No puedes dejar esto vacio.")
                continue
            numero = int(valor)
            if 0 <= numero <= 9:
                return numero
            else:
                print("Debe ser entre 0 y 9.")
        except ValueError:
            print("Debes ingresar un numero valido.")

def ingresar_numero(tablero, inicial, solucion, errores):
    while True:
        try:
            posicion = input("\nPosicion (fila-columna, ej: 3-5) o 'salir': ").strip().lower()
            
            if posicion == 'salir':
                return errores, True
            
            if '-' not in posicion:
                print("Formato incorrecto. Usa: fila-columna (ejemplo: 3-5)")
                continue
            
            partes = posicion.split('-')
            if len(partes) != 2:
                print("Formato incorrecto. Usa: fila-columna (ejemplo: 3-5)")
                continue
            
            fila = int(partes[0]) - 1
            col = int(partes[1]) - 1
            
            if not (0 <= fila <= 8 and 0 <= col <= 8):
                print("Fila y columna deben estar entre 1 y 9.")
                continue
            
            break
        except ValueError:
            print("Debes ingresar numeros validos.")
    
    if inicial[fila][col] != 0:
        print("No puedes modificar los numeros iniciales.")
        return errores, False
    
    numero = validar_entrada_numero("Numero (1-9, o 0 para borrar): ")
    
    if numero == 0:
        tablero[fila][col] = 0
        print("Numero borrado.")
        return errores, False
    
    if es_movimiento_valido(tablero, fila, col, numero):
        if numero == solucion[fila][col]:
            tablero[fila][col] = numero
            print("Correcto!")
            return errores, False
        else:
            errores += 1
            print(f"Incorrecto! Ese no es el numero correcto. Errores: {errores}/3")
            if errores >= 3:
                print("\nHas perdido! Demasiados errores.")
                return errores, True
            return errores, False
    else:
        errores += 1
        print(f"Movimiento invalido! Ese numero viola las reglas. Errores: {errores}/3")
        if errores >= 3:
            print("\nHas perdido! Demasiados errores.")
            return errores, True
        return errores, False

def verificar_ganador(tablero, solucion):
    for i in range(9):
        for j in range(9):
            if tablero[i][j] == 0:
                return False
            if tablero[i][j] != solucion[i][j]:
                return False
    return True

def mostrar_menu_principal():
    print("\n" + "=" * 60)
    print("                    SUDOKU - NIVEL FACIL")
    print("=" * 60)
    print("  1. Jugar")
    print("  2. Ver reglas")
    print("  3. Salir")
    print("=" * 60)

def jugar():
    tablero, solucion, inicial = inicializar_tablero()
    errores = 0
    
    print("Comienza a jugar! Escribe 'salir' para volver al menu.\n")
    
    while True:
        mostrar_tablero(tablero, inicial, errores)
        
        errores, debe_salir = ingresar_numero(tablero, inicial, solucion, errores)
        
        if debe_salir:
            jugar_nuevo = input("\nQuieres jugar de nuevo? (s/n): ").lower()
            if jugar_nuevo == 's':
                tablero, solucion, inicial = inicializar_tablero()
                errores = 0
                print("Comienza a jugar! Escribe 'salir' para volver al menu.\n")
            else:
                break
        elif verificar_ganador(tablero, solucion):
            mostrar_tablero(tablero, inicial, errores)
            print("\n" + "=" * 60)
            print("  Felicidades! Has completado el Sudoku!")
            print("=" * 60)
            jugar_nuevo = input("\nQuieres jugar de nuevo? (s/n): ").lower()
            if jugar_nuevo == 's':
                tablero, solucion, inicial = inicializar_tablero()
                errores = 0
                print("Comienza a jugar! Escribe 'salir' para volver al menu.\n")
            else:
                break

def main():
    print("\n" + "=" * 60)
    print("          BIENVENIDO AL JUEGO DE SUDOKU")
    print("=" * 60)
    
    while True:
        mostrar_menu_principal()
        
        while True:
            try:
                opcion = int(input("Elige opcion (1-3): "))
                if 1 <= opcion <= 3:
                    break
                else:
                    print("Opcion debe ser 1, 2 o 3.")
            except ValueError:
                print("Debes ingresar un numero valido.")
        
        if opcion == 1:
            jugar()
        elif opcion == 2:
            mostrar_reglas()
            input("\nPresiona Enter para volver...")
        elif opcion == 3:
            print("\n" + "=" * 60)
            print("     Gracias por jugar! Hasta luego!")
            print("=" * 60 + "\n")
            break

if __name__ == "__main__":
    main()