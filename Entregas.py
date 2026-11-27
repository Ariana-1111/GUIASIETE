import time


def obtener_entregas_iniciales():
    return [
        {
            "codigo": "EST-001",
            "archivo": "lab7_ana_final.py",
            "intentos": 1,
            "puntaje": 18,
            "observacion": "Codigo claro y caso base valido",
        },
        {
            "codigo": "EST-002",
            "archivo": "entrega_luis_v2.py",
            "intentos": 2,
            "puntaje": 16,
            "observacion": "Mejoro validacion de negativos",
        },
        {
            "codigo": "EST-003",
            "archivo": "proyecto_carla_final_v2.py",
            "intentos": 2,
            "puntaje": 20,
            "observacion": "Excelente comparacion iterativa",
        },
        {
            "codigo": "EST-004",
            "archivo": "tarea_diego_borrador.py",
            "intentos": 1,
            "puntaje": 13,
            "observacion": "Falta controlar lista vacia",
        },
        {
            "codigo": "EST-005",
            "archivo": "informe_sofia_final.py",
            "intentos": 3,
            "puntaje": 19,
            "observacion": "Pruebas completas documentadas",
        },
        {
            "codigo": "EST-006",
            "archivo": "practica_mateo_v1.py",
            "intentos": 1,
            "puntaje": 15,
            "observacion": "Busqueda recursiva funcional",
        },
        {
            "codigo": "EST-007",
            "archivo": "solucion_valeria_v2.py",
            "intentos": 2,
            "puntaje": 17,
            "observacion": "Buen manejo de indices",
        },
        {
            "codigo": "EST-008",
            "archivo": "codigo_bruno_final.py",
            "intentos": 1,
            "puntaje": 14,
            "observacion": "Cumple requerimientos basicos",
        },
    ]


def limpiar_texto(texto):
    return " ".join(texto.strip().split())


def validar_entero(texto, minimo, maximo):
    limpio = limpiar_texto(texto)
    if not limpio:
        return None
    if limpio[0] in "+-":
        cuerpo = limpio[1:]
        if not cuerpo or not (cuerpo.isascii() and cuerpo.isdecimal()):
            return None
    elif not (limpio.isascii() and limpio.isdecimal()):
        return None
    valor = int(limpio)
    if minimo <= valor <= maximo:
        return valor
    return None


def validar_codigo_busqueda(texto):
    limpio = limpiar_texto(texto)
    if not (2 <= len(limpio) <= 12):
        return None
    if not all(caracter.isalnum() or caracter == "-" for caracter in limpio):
        return None
    if not any(caracter.isalnum() for caracter in limpio):
        return None
    return limpio.upper()


def validar_palabra_clave(texto):
    limpio = limpiar_texto(texto)
    if not (1 <= len(limpio) <= 20):
        return None
    if " " in limpio:
        return None
    return limpio.lower()


def sumar_puntajes_recursivo(entregas, indice=0):
    if indice >= len(entregas):
        return 0
    return entregas[indice]["puntaje"] + sumar_puntajes_recursivo(entregas, indice + 1)


def sumar_puntajes_iterativo(entregas):
    total = 0
    for entrega in entregas:
        total += entrega["puntaje"]
    return total


def buscar_codigo_recursivo(entregas, codigo_objetivo, indice=0):
    if indice >= len(entregas):
        return -1
    if entregas[indice]["codigo"].lower() == codigo_objetivo.lower():
        return indice
    return buscar_codigo_recursivo(entregas, codigo_objetivo, indice + 1)


def buscar_codigo_iterativo(entregas, codigo_objetivo):
    objetivo = codigo_objetivo.lower()
    for indice in range(len(entregas)):
        if entregas[indice]["codigo"].lower() == objetivo:
            return indice
    return -1


def contar_archivos_palabra_recursivo(entregas, palabra_clave, indice=0):
    if indice >= len(entregas):
        return 0
    coincide = 1 if palabra_clave.lower() in entregas[indice]["archivo"].lower() else 0
    return coincide + contar_archivos_palabra_recursivo(entregas, palabra_clave, indice + 1)


def contar_archivos_palabra_iterativo(entregas, palabra_clave):
    clave = palabra_clave.lower()
    total = 0
    for entrega in entregas:
        if clave in entrega["archivo"].lower():
            total += 1
    return total


def factorial_recursivo(n):
    if n <= 1:
        return 1
    return n * factorial_recursivo(n - 1)


def potencia_recursiva(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia_recursiva(base, exponente - 1)


def medir_ejecucion(funcion, *args):
    inicio = time.perf_counter()
    resultado = funcion(*args)
    duracion_ms = (time.perf_counter() - inicio) * 1000
    return resultado, duracion_ms


def listar_entregas(entregas):
    print("\n--- LISTADO DE ENTREGAS DIGITALES REGISTRADAS ---")
    if not entregas:
        print("[AVISO] No existen entregas registradas.")
        return

    encabezado = (
        f"{'Codigo':<9} | {'Archivo':<28} | {'Intentos':<8} | "
        f"{'Puntaje':<7} | {'Observacion':<34}"
    )
    print(encabezado)
    print("-" * len(encabezado))
    for entrega in entregas:
        print(
            f"{entrega['codigo']:<9} | {entrega['archivo']:<28} | "
            f"{entrega['intentos']:<8} | {entrega['puntaje']:<7} | "
            f"{entrega['observacion']:<34}"
        )
    print(f"\nTotal de entregas registradas: {len(entregas)}")


def opcion_sumatoria_puntajes(entregas):
    print("\n--- SUMATORIA DE PUNTAJES (RECURSIVA VS ITERATIVA) ---")
    if not entregas:
        print("[AVISO] Lista vacia. Sumatoria obtenida: 0.")
        return

    suma_rec, tiempo_rec = medir_ejecucion(sumar_puntajes_recursivo, entregas, 0)
    suma_ite, tiempo_ite = medir_ejecucion(sumar_puntajes_iterativo, entregas)
    promedio = suma_rec / len(entregas)

    print(f"Sumatoria recursiva: {suma_rec} puntos ({tiempo_rec:.6f} ms | profundidad: {len(entregas) + 1} llamadas)")
    print(f"Sumatoria iterativa: {suma_ite} puntos ({tiempo_ite:.6f} ms | memoria adicional: O(1))")
    print(f"Promedio del curso:  {promedio:.2f} / 20.00")
    print(f"Equivalencia:        {'COINCIDEN' if suma_rec == suma_ite else 'DIFERENCIA DETECTADA'}")


def opcion_buscar_codigo(entregas):
    print("\n--- BUSQUEDA DE CODIGO DE ESTUDIANTE (RECURSIVA VS ITERATIVA) ---")
    while True:
        entrada = limpiar_texto(input("Codigo a buscar (ej. EST-005, 'x' para cancelar): "))
        if entrada.lower() == "x":
            print("[AVISO] Operacion cancelada.")
            return
        codigo = validar_codigo_busqueda(entrada)
        if codigo is None:
            print("[ERROR] Codigo invalido. Use entre 2 y 12 caracteres (letras, numeros o guion, sin espacios).")
            continue
        break

    pos_rec, tiempo_rec = medir_ejecucion(buscar_codigo_recursivo, entregas, codigo, 0)
    pos_ite, tiempo_ite = medir_ejecucion(buscar_codigo_iterativo, entregas, codigo)

    if pos_rec != -1:
        entrega = entregas[pos_rec]
        print(f"\n[EXITO] Entrega localizada en indice {pos_rec} (posicion {pos_rec + 1}):")
        print(f"Codigo:      {entrega['codigo']}")
        print(f"Archivo:     {entrega['archivo']}")
        print(f"Intentos:    {entrega['intentos']}")
        print(f"Puntaje:     {entrega['puntaje']}")
        print(f"Observacion: {entrega['observacion']}")
    else:
        print(f"\n[AVISO] El codigo '{codigo}' no se encuentra registrado (retorno: -1).")

    print(f"\nIndice recursivo: {pos_rec} ({tiempo_rec:.6f} ms)")
    print(f"Indice iterativo: {pos_ite} ({tiempo_ite:.6f} ms)")
    print(f"Equivalencia:     {'COINCIDEN' if pos_rec == pos_ite else 'DIFERENCIA DETECTADA'}")


def opcion_contar_palabra_clave(entregas):
    print("\n--- CONTEO DE ARCHIVOS POR PALABRA CLAVE (RECURSIVO VS ITERATIVO) ---")
    while True:
        entrada = limpiar_texto(input("Palabra clave (ej. final, v2, 'x' para cancelar): "))
        if entrada.lower() == "x":
            print("[AVISO] Operacion cancelada.")
            return
        clave = validar_palabra_clave(entrada)
        if clave is None:
            print("[ERROR] Palabra clave invalida. Ingrese de 1 a 20 caracteres sin espacios.")
            continue
        break

    conteo_rec, tiempo_rec = medir_ejecucion(contar_archivos_palabra_recursivo, entregas, clave, 0)
    conteo_ite, tiempo_ite = medir_ejecucion(contar_archivos_palabra_iterativo, entregas, clave)

    print(f"\nArchivos que contienen '{clave}':")
    encontrados = [e for e in entregas if clave in e["archivo"].lower()]
    if encontrados:
        for entrega in encontrados:
            print(f"- {entrega['codigo']} | {entrega['archivo']} | Puntaje: {entrega['puntaje']}")
    else:
        print("- Ningun archivo coincide con la palabra clave.")

    print(f"\nConteo recursivo: {conteo_rec} ({tiempo_rec:.6f} ms | profundidad: {len(entregas) + 1} llamadas)")
    print(f"Conteo iterativo: {conteo_ite} ({tiempo_ite:.6f} ms)")
    print(f"Equivalencia:     {'COINCIDEN' if conteo_rec == conteo_ite else 'DIFERENCIA DETECTADA'}")


def opcion_funciones_simples():
    print("\n--- FUNCIONES RECURSIVAS SIMPLES (FACTORIAL Y POTENCIA) ---")
    while True:
        print("\n1. Calcular factorial recursivo n! (dominio seguro: 0 a 100)")
        print("2. Calcular potencia recursiva a^b (base: -50 a 50 | exponente: 0 a 30)")
        print("x. Volver al menu principal")
        subopcion = limpiar_texto(input("Seleccione una opcion (1, 2 o x): ")).lower()

        if subopcion == "x":
            return

        if subopcion == "1":
            while True:
                entrada = limpiar_texto(input("Ingrese entero n (0-100, 'x' cancelar): "))
                if entrada.lower() == "x":
                    break
                n = validar_entero(entrada, 0, 100)
                if n is None:
                    print("[ERROR] Valor invalido. Ingrese un entero no negativo entre 0 y 100.")
                    continue
                resultado, duracion = medir_ejecucion(factorial_recursivo, n)
                llamadas = 1 if n <= 1 else n
                print(f"[EXITO] {n}! = {resultado}")
                print(f"Llamadas en pila: {llamadas} | Tiempo: {duracion:.6f} ms")
                break

        elif subopcion == "2":
            while True:
                entrada_base = limpiar_texto(input("Base entera (-50 a 50, 'x' cancelar): "))
                if entrada_base.lower() == "x":
                    base = None
                    break
                base = validar_entero(entrada_base, -50, 50)
                if base is None:
                    print("[ERROR] Base invalida. Ingrese un entero entre -50 y 50.")
                    continue
                break
            if base is None:
                continue

            while True:
                entrada_exp = limpiar_texto(input("Exponente no negativo (0 a 30, 'x' cancelar): "))
                if entrada_exp.lower() == "x":
                    exponente = None
                    break
                exponente = validar_entero(entrada_exp, 0, 30)
                if exponente is None:
                    print("[ERROR] Exponente invalido. Ingrese un entero entre 0 y 30.")
                    continue
                break
            if exponente is None:
                continue

            resultado, duracion = medir_ejecucion(potencia_recursiva, base, exponente)
            print(f"[EXITO] {base}^{exponente} = {resultado}")
            print(f"Llamadas en pila: {exponente + 1} | Tiempo: {duracion:.6f} ms")

        else:
            print("[ERROR] Opcion invalida. Ingrese 1, 2 o x.")


def ejecutar_pruebas_comprobacion(entregas):
    print("\n--- SUITE DE PRUEBAS DE COMPROBACION Y EQUIVALENCIA ---")
    pruebas = [
        ("Caso base (0! y 5^0)", (factorial_recursivo(0), potencia_recursiva(5, 0)), (1, 1)),
        ("Caso recursivo simple (5! y 2^4)", (factorial_recursivo(5), potencia_recursiva(2, 4)), (120, 16)),
        (
            "Lista vacia (suma, busqueda, conteo)",
            (
                sumar_puntajes_recursivo([], 0),
                buscar_codigo_recursivo([], "EST-001", 0),
                contar_archivos_palabra_recursivo([], "final", 0),
            ),
            (0, -1, 0),
        ),
        ("Codigo existente (EST-005)", buscar_codigo_recursivo(entregas, "EST-005", 0), 4),
        ("Codigo inexistente (EST-999)", buscar_codigo_recursivo(entregas, "EST-999", 0), -1),
        (
            "Comparacion iterativa vs recursiva",
            (
                sumar_puntajes_recursivo(entregas, 0) == sumar_puntajes_iterativo(entregas),
                buscar_codigo_recursivo(entregas, "EST-005", 0) == buscar_codigo_iterativo(entregas, "EST-005"),
                contar_archivos_palabra_recursivo(entregas, "final", 0) == contar_archivos_palabra_iterativo(entregas, "final"),
            ),
            (True, True, True),
        ),
    ]

    encabezado = f"{'Prueba':<36} | {'Esperado':<18} | {'Obtenido':<18} | {'Estado':<10}"
    print(encabezado)
    print("-" * len(encabezado))
    aprobadas = 0
    for nombre, obtenido, esperado in pruebas:
        estado = "APROBADA" if obtenido == esperado else "FALLO"
        if estado == "APROBADA":
            aprobadas += 1
        print(f"{nombre:<36} | {str(esperado):<18} | {str(obtenido):<18} | {estado:<10}")

    print(f"\nResumen: {aprobadas}/{len(pruebas)} pruebas superadas exitosamente.")


def mostrar_menu():
    print("\n" + "=" * 66)
    print("    SISTEMA DE ANALISIS DE ENTREGAS DIGITALES - RECURSIVIDAD")
    print("=" * 66)
    print("1. Listar las 8 entregas digitales simuladas")
    print("2. Calcular sumatoria de puntajes (recursiva vs iterativa)")
    print("3. Buscar codigo de estudiante (recursiva vs iterativa)")
    print("4. Contar archivos por palabra clave (recursivo vs iterativo)")
    print("5. Funciones recursivas simples (factorial y potencia)")
    print("6. Ejecutar pruebas de comprobacion (casos limite y equivalencia)")
    print("7. Salir del programa")
    print("-" * 66)


def ejecutar_sistema():
    entregas = obtener_entregas_iniciales()

    try:
        while True:
            mostrar_menu()
            opcion = limpiar_texto(input("Seleccione una opcion (1-7): "))

            if opcion == "1":
                listar_entregas(entregas)
            elif opcion == "2":
                opcion_sumatoria_puntajes(entregas)
            elif opcion == "3":
                opcion_buscar_codigo(entregas)
            elif opcion == "4":
                opcion_contar_palabra_clave(entregas)
            elif opcion == "5":
                opcion_funciones_simples()
            elif opcion == "6":
                ejecutar_pruebas_comprobacion(entregas)
            elif opcion == "7":
                print("\n[EXITO] Sesion finalizada correctamente.")
                break
            else:
                print("[ERROR] Opcion invalida. Ingrese un numero del 1 al 7.")
    except (KeyboardInterrupt, EOFError):
        print("\n[AVISO] Ejecucion interrumpida de forma segura. Cerrando sistema...")


if __name__ == "__main__":
    ejecutar_sistema()