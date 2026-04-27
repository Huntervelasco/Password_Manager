
import json
import os
archivo = "cuentas.json"

def guardar_datos():
    datos = {
        "conta_id": conta_id,
        "cuentas": cuentas
    }

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)


def cargar_datos():
    global cuentas, conta_id

    if not os.path.isfile(archivo):
        return

    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    cuentas = datos.get("cuentas", [])
    conta_id = datos.get("conta_id", 0)

cuentas = [
    {
        "id": 1,
        "servicio": "gmail",
        "usuario": "hunt@gmail.com",
        "password": "12345"

    }




]

conta_id = 1

def CheckSA():
    if not cuentas:
        print("no hay cuentas ni datos por el momento")
        return
    for cuenta in cuentas:
        print(f"[{cuenta['id']}] \nCorreo: {cuenta['usuario']} \nPassword: {cuenta['password']}")


def Agregar_Cuentas():
    new_account = input("Ingrese la nueva cuenta: ")
    global conta_id
    if not new_account:
        print("Nombre invalido")
        return
    for cuenta in cuentas:
        if cuenta['usuario'] == new_account:
            print("Esta cuenta ya esta guardada")
            return
    servicio = input("Ingrese el servicio (gmail, hotmail, icloud, etc): \n").lower().strip()
    psswd = input("Contraseña de la cuenta: ")

    conta_id += 1
    cuentas.append({
        "id": conta_id,
        "usuario": new_account,
        "servicio": servicio,
        "password": psswd
    })
    guardar_datos()

def buscar_servicio():
    servicio = input("Ingrese el servicio para mostrarle las cuentas anexadas com ese servicio: ")
    if not servicio:
        print("Respuesta invalida")
        return
    for cuenta in cuentas:
        if cuenta["servicio"] == servicio:
            print(cuenta["usuario"])



def editar_cuenta():
    option_1 = input("Que opcion eliges\n(1)Cambiar nombre de la cuenta\n(2)Cambiar contraseña:\n")
    if not option_1:
        print("Respuesta invalida")
        return
    try:
        option_1 = int(option_1)
        if option_1 < 1 or option_1 > 2:
            print("respuesta invalida")
            return
    except ValueError:
        print("Respuesta invalida")
        return

    if option_1 == 1:
        nombre = input("dame la cuenta que quieres cambiar el nombre: ")
        if not nombre:
            print("respuesta invalida")
            return
        for cuenta in cuentas:
            if cuenta['usuario'] == nombre:
                new_name = input("Ingrese el nuevo nombre de la cuenta: ")
                cuenta['usuario'] = new_name
                print(f"Nombre de la cuenta cambiado a {new_name}")
                guardar_datos()

    elif option_1 == 2:
        nombre_cuenta = input("Dame el nombre de la cuenta: ")
        if not nombre_cuenta:
            print("respuesta invalida")
            return
        for cuenta in cuentas:
            if cuenta['usuario'] == nombre_cuenta:
                old_password = input("dame la contraseña pasada: ")
                if not old_password:
                    print("respuesta invalida")
                    return
                if cuenta['password'] == old_password:
                    new_password = input("Dame la nueva contraseña: ")
                    if not new_password:
                        print("Respuesta invalida")
                        return
                    cuenta['password'] = new_password
                    print("Contraseña cambiada exitosamente")
                    guardar_datos()
                else:
                    print("contraseña incorrecta")
                    return
            else:
                print("no se encontro la cuenta")
                return


def eliminar_cuenta():
    global conta_id
    name_account = input("Dame el nombre de la cuenta a eliminar: ")
    if not name_account:
        print("respuesta invalida")
        return
    for cuenta in cuentas:
        if cuenta['usuario'] == name_account:
            cuentas.remove(cuenta)
            print("tarea eliminada")
            guardar_datos()
        else:
            print("no se encontra la cuenta")
            return


import random
import string


def generar_password(longitud=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(caracteres) for _ in range(longitud))



    account = input("dame la cuenta de la cual quieres cambiar la contraseña: ")
    if not account:
        print("respuesta invalida")
        return
    for cuenta in cuentas:
        if cuenta['usuario'] == account:
            cuenta['password'] = password
            print("contraseña cambiada exitosamente")
            guardar_datos()

        else:
            print("No se encontro la cuenta")
            return



def salir():
    print("gracias por usar el programa")
    guardar_datos()

cargar_datos()
while True:
    print("\n1. Ver cuentas guardadas")
    print("2. Agregar cuenta")
    print("3. Buscar cuenta por servicio")
    print("4. Editar cuenta")
    print("5. Eliminar cuenta")
    print("6. Generar contraseña segura")
    print("7. Salir")

    option_main = input("Que opcion eliges?: ")
    try:
        option_main = int(option_main)
        if option_main < 1 or option_main > 7:
            print("respuesta invalida")
            continue
    except ValueError:
        print("respuesta invalida")
        continue

    if option_main == 1:
        CheckSA()
    elif option_main == 2:
        Agregar_Cuentas()
    elif option_main == 3:
        buscar_servicio()
    elif option_main == 4:
        editar_cuenta()
    elif option_main == 5:
        eliminar_cuenta()
    elif option_main == 6:
        generar_password()
    elif option_main == 7:
        salir()
        break



