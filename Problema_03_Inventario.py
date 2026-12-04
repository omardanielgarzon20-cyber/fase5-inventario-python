
# Fase 5 - Fundamentos de Programacion
# Problema 3 - Control de inventario

# Matriz que almacena los datos de los articulos
inventario = [
    ["A001", "Cuadernos", 4, 10],
    ["A002", "Lapices", 15, 10],
    ["A003", "Borradores", 7, 7],
    ["A004", "Carpetas", 2, 8],
    ["A005", "Marcadores", 0, 5]
]


# Funcion para determinar la cantidad a pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Generacion del informe
print("INFORME DE REABASTECIMIENTO")
print("--------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad_pedir(
        stock_actual, stock_minimo
    )

    print(f"{codigo} - {nombre}: pedir {cantidad} unidades")
