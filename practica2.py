'''
        practica2.py
        Crear un programa que tenga un menu con las siguientes opciones:
        1. Suma
        2.Resta
        3.Multiplicacion
        4.Division
        5.Salir
        Cada opcion debe ser una funcion diferente
        '''
        
def suma():
    print(" Suma ")
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    resultado = a + b
    print("Resultado: {} + {} = {}\n".format(a, b, resultado))

def resta():
    print(" Resta ")
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    resultado = a - b
    print("Resultado: {} - {} = {}\n".format(a, b, resultado))

def multiplicacion():
    print(" Multiplicación ")
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    resultado = a * b
    print("Resultado: {} × {} = {}\n".format(a, b, resultado))

def division():
    print(" División ")
    a = float(input("Ingresa el numerador: "))
    b = float(input("Ingresa el denominador: "))
    if b != 0:
        resultado = a / b
        print("Resultado: {} ÷ {} = {}\n".format(a, b, resultado))
    else:
        print("Error: No se puede dividir entre cero.\n")

def mostrar_menu():
    print("""
    ========== MENÚ ==========
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Salir
    ===========================
    """)

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ")
        
        if opcion == "1":
            suma()
        elif opcion == "2":
            resta()
        elif opcion == "3":
            multiplicacion()
        elif opcion == "4":
            division()
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.\n")

# Ejecutar el programa
if __name__ == "__main__":
    main()