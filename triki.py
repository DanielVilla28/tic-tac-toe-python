from random import randrange

# Llena el tablero de una matriz 3x3 del 1 al 9
tablero = [[(3*j)+(i+1) for i in range(3)] for j in range(3)]

# Dibujo la forma del tablero del Tic-Tac-Toe con cada elemento de la matriz la cual actualizara el dibujo del tablero
def dibujar_tablero(matriz):
    print(f'''+-------+-------+-------+
|       |       |       |
|   {matriz[0][0]}   |   {matriz[0][1]}   |   {matriz[0][2]}   |
|       |       |       |''')
    print(f'''+-------+-------+-------+
|       |       |       |
|   {matriz[1][0]}   |   {matriz[1][1]}   |   {matriz[1][2]}   |
|       |       |       |''')
    print(f'''+-------+-------+-------+
|       |       |       |
|   {matriz[2][0]}   |   {matriz[2][1]}   |   {matriz[2][2]}   |
|       |       |       |
+-------+-------+-------+''')       

# Este diccionario es para representar las posiciones de la matriz, más no su contenido
posiciones_matriz = {
    1:(0,0),
    2:(0,1),
    3:(0,2),
    4:(1,0),
    5:(1,1),
    6:(1,2),
    7:(2,0),
    8:(2,1),
    9:(2,2),
}

# Esta función retorna el número aleatorio por la maquina para jugar
def juego_maquina():
    return randrange(1,10)


'''Esta función determina que el usuario ingrese un número, que no sea una letra o una entrada vacia, un 
enter sin ingresar ningún número'''
def juego_usuario():
    while True:
        try:
            jugado = int(input("Ingrese su movimiento: "))
            return jugado
        except ValueError:
            print("Debe Ingresar un número")

# Esta función valida que el número ingresado por el usuario este entre el rango del cuadro, del  1 al 9
def verificar_jugada_usuario():
    while True:
        jugada = juego_usuario()
        if jugada < 1 or jugada > 9:
            print("Movimiento invalido")
            continue
        return jugada

'''Aqui se verifica las jugadas de la maquina y el usuario, que el numero de cuadro este disponible, que no tenga 
'X' o 'O'''
def verificar_jugadas(matriz, tipo):
    jugada_invalida = True
    while jugada_invalida:
        if tipo == 1:
            jugada = verificar_jugada_usuario()
        else:
            jugada = juego_maquina()

        posicion_jugador = posiciones_matriz[jugada]
        fila, columna = posicion_jugador
        valor_posicion = matriz[fila][columna]

        '''Se hace esta validación de tipo, porque la maquina puede aleatoriamente escoger un cuadro que no este 
        disponible muchas veces, ya que la jugada de la maquina es calculada por una función aleatoria'''
        if  tipo == 2 and (valor_posicion == 'X' or valor_posicion == 'O'):
            jugada_invalida = True

        elif tipo == 1 and (valor_posicion == 'X' or valor_posicion == 'O'):
            print("Movimiento invalido")
            jugada_invalida = True
        else:
            jugada_invalida = False

    if tipo == 1:
        matriz[fila][columna] = 'O'
        return matriz
    elif tipo == 2:
        matriz[fila][columna] = 'X'
        return matriz


jugadas_ganadoras = [(1,2,3), (1,4,7), (7,8,9), (3,6,9)]
jugadas_perdedoras = [(1,2,3), (4,5,6), (7,8,9), (1,4,7), (3,6,9), (1,5,9), (3,5,7), (2,5,8)]

'''En esta función se realiza el desarrollo del juego, se aceptan las jugadas, se dibuja el tablero y se decide 
quien gana, pierde o si es empate'''
def jugar_tablero(matriz):
    contador_usuario = 0
    contador_maquina = 0
    contador_empate = 1
    matriz[1][1] = 'X'
    dibujar_tablero(matriz)
    while True:
        verificar_jugadas(matriz, 1)
        dibujar_tablero(matriz)
        for tupla in jugadas_ganadoras:
            for elemento in tupla:
                posicion = posiciones_matriz[elemento]
                fila,columna = posicion
                valor_posicion = matriz[fila][columna]
                if valor_posicion == 'O':
                    contador_usuario += 1
            if contador_usuario == 3:
                break
            else:
                contador_usuario = 0
        if contador_usuario == 3:
            print("¡ Has Ganado !")
            break

        contador_empate += 1

        verificar_jugadas(matriz, 2)
        dibujar_tablero(matriz)
        for tupla in jugadas_perdedoras:
            for elemento in tupla:
                posicion = posiciones_matriz[elemento]
                fila, columna = posicion
                valor_posicion = matriz[fila][columna]
                if valor_posicion == 'X':
                    contador_maquina += 1
            if contador_maquina == 3:
                break
            else:
                contador_maquina = 0
        if contador_maquina == 3:
            print("¡ Has perdido !")
            break
        contador_empate += 1

        if contador_empate == 9:
            print("¡ Empate !")
            break

jugar_tablero(tablero)
