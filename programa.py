# Nombre del estudiante: Damian Henao
# Grupo: (Tu grupo)
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia

# Función para validar números enteros
def leer_entero(mensaje):

    while True:

        try:
            valor = int(input(mensaje))

            if valor < 0:
                print("No se permiten números negativos.")
            else:
                return valor

        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")

# Función para validar texto
def leer_texto(mensaje):

    while True:

        texto = input(mensaje)

        if texto.strip() == "":
            print("El campo no puede estar vacío.")
        else:
            return texto

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Matriz principal
sesiones = []

# Contadores
alto = 0
medio = 0
bajo = 0

print("CLASIFICACIÓN DE COMPROMISO DE CLIENTES")

cantidad = leer_entero("\nIngrese la cantidad de sesiones a registrar: ")

# Registro de datos
for i in range(cantidad):

    print(f"\n--- SESIÓN {i+1} ---")

    id_cliente = leer_texto("Ingrese el ID del cliente: ")

    duracion = leer_entero("Ingrese la duración de la sesión en segundos: ")

    clics = leer_entero("Ingrese la cantidad de clics: ")

    clasificacion = clasificar_compromiso(duracion, clics)

    # Guardar en matriz
    sesiones.append([id_cliente, duracion, clics, clasificacion])

    # Contadores
    if clasificacion == "Alto":
        alto += 1

    elif clasificacion == "Medio":
        medio += 1

    else:
        bajo += 1

# Mostrar informe
print("\n========== INFORME FINAL ==========")

for sesion in sesiones:

    print("\n--------------------------------")
    print(f"ID Cliente: {sesion[0]}")
    print(f"Duración: {sesion[1]} segundos")
    print(f"Clics: {sesion[2]}")
    print(f"Nivel de compromiso: {sesion[3]}")

# Estadísticas finales
print("\n========== ESTADÍSTICAS ==========")

print(f"Clientes con compromiso ALTO: {alto}")
print(f"Clientes con compromiso MEDIO: {medio}")
print(f"Clientes con compromiso BAJO: {bajo}")

print("\nPrograma finalizado correctamente.")