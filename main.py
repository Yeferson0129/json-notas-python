import json

ARCHIVO = "datos.json"


def leer_json():
    with open(ARCHIVO, "r") as archivo:
        return json.load(archivo)


def guardar_json(datos):
    with open(ARCHIVO, "w") as archivo:
        json.dump(datos, archivo, indent=4)


def leer_notas():

    datos = leer_json()

    if not datos:
        print("\nLista vacía")
        return

    for dato in datos:
        print(f"{dato['id']} - {dato['nota']}")


def agregar_notas():

    datos = leer_json()

    id_nota = input(
        "Escribe el ID de la nota: "
    )

    nota = input(
        "Escribe tu nota aquí: "
    )

    nueva_nota = {
        "id": id_nota,
        "nota": nota
    }

    datos.append(nueva_nota)

    guardar_json(datos)

    print("Nota guardada con éxito")


def remover_nota():

    datos = leer_json()

    id_remove = input(
        "ID a borrar: "
    )

    encontrado = False

    for nota in datos:

        if nota["id"] == id_remove:

            datos.remove(nota)

            guardar_json(datos)

            encontrado = True

            print("Nota eliminada")

            break

    if not encontrado:
        print("Nota no encontrada")


def buscar_nota():

    datos = leer_json()

    id_buscar = input(
        "Elige el ID de la nota: "
    )

    encontrado = False

    for dato in datos:

        if dato["id"] == id_buscar:

            print(
                f"{dato['id']} - {dato['nota']}"
            )

            encontrado = True

    if not encontrado:
        print("Nota no encontrada")


while True:

    print("\n1. Leer notas")
    print("2. Agregar nota")
    print("3. Remover nota")
    print("4. Buscar nota")
    print("5. Salir")

    try:

        opcion = int(
            input(
                "Elige una opción (1-5): "
            )
        )

        if opcion == 1:
            leer_notas()

        elif opcion == 2:
            agregar_notas()

        elif opcion == 3:
            remover_nota()

        elif opcion == 4:
            buscar_nota()

        elif opcion == 5:
            print("Adiós")
            break

        else:
            print("Opción inválida")

    except ValueError:
        print("Coloca solo números")