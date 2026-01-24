
sumando = 3
repeticiones = 4


i = 0
total_suma = 0
cadena_resultado = ""


while i < repeticiones:
    total_suma += sumando
    cadena_resultado += str(sumando)

    i += 1
    
    if i < repeticiones:
        cadena_resultado += "+"

print("salida: {}={}".format(cadena_resultado, total_suma))