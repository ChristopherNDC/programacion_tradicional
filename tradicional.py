def regisrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    return nombre, especie, edad
def mostrar_mascota(nombre, especie, edad):
    print("\nInformación de la mascota:")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

nombre, especie, edad = regisrar_mascota()
mostrar_mascota(nombre, especie, edad)
