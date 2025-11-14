# algoritmo de Bresenham
def bresenham(x0, y0, x1, y1):
    # línea entre (x0, y0) y (x1, y1) con Bresenham

    # diferencia entre los ejes x e y
    deltax = x1 - x0
    deltay = y1 - y0

    # imprimir los deltas
    print(f"Calcular línea de ({x0},{y0}) a ({x1},{y1})")
    print(f"delta_x: {deltax}, delta_y: {deltay}")

    # calcular P = 2dy - dx
    parametro_decision = 2 * deltay - deltax
    print(f"Parámetro de decisión: {parametro_decision}")

    # punto inicial.
    x = x0
    y = y0

    # guardar todos los píxeles de la línea
    linea = []

    # bucle
    # hay que avanzar sobre el eje 'X', desde el inicio hasta el final
    # pero decidir si 'y' aumenta o se queda igual
    for x in range(x0, x1 + 1):

        # añadir el píxel actual (x, y)
        linea.append((x, y))

        # con el parámetro de decisión hay que elegir el siguiente píxel
        if parametro_decision < 0:
            # la línea está más cerca del píxel de abajo
            # No aumentar 'y'

            # actualizar P
            parametro_decision = parametro_decision + 2 * deltay
        else:
            # la línea está más cerca del píxel de arriba
            # aumentar 'y'
            y = y + 1

            # actualizar P
            parametro_decision = parametro_decision + 2 * deltay - 2 * deltax

    # lista completa
    return linea

# llamar a la función
if __name__ == "__main__":
    # punto de inicio y fin para la línea
    inicio = (1, 100)
    fin = (11,20)

    # función.
    pixeles = bresenham(inicio[0], inicio[1], fin[0], fin[1])

    # imprimir resultado -> lista
    print("\nLos píxeles son:")
    print(pixeles)
    
