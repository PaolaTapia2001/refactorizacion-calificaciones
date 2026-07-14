import os

# Constantes para configuración
ARCHIVO_NOTAS = "notas.txt"
NOTA_APROBACION = 7

def registrar_calificaciones(nombre, n1, n2, n3):
    """Calcula el promedio y guarda los datos en el archivo."""
    if nombre != "" and all(n >= 0 for n in [n1, n2, n3]):
        promedio = (n1 + n2 + n3) / 3
        estado = "APROBADO" if promedio >= NOTA_APROBACION else "REPROBADO"
        
        with open(ARCHIVO_NOTAS, "a") as f:
            f.write(f"{nombre},{n1},{n2},{n3},{promedio:.2f},{estado}\n")
        print(f"Registro de {nombre} guardado correctamente.")
    else:
        print("Datos incorrectos.")

def listar_registros():
    """Lee y muestra todos los registros almacenados."""
    if not os.path.exists(ARCHIVO_NOTAS):
        print("No existen registros.")
        return

    print("-" * 70)
    with open(ARCHIVO_NOTAS, "r") as f:
        for linea in f:
            datos = linea.strip().split(",")
            print(" | ".join(datos))

def mostrar_estadisticas():
    """Calcula y muestra el conteo de aprobados y reprobados."""
    if not os.path.exists(ARCHIVO_NOTAS):
        print("No existen registros.")
        return

    aprobados = 0
    reprobados = 0
    
    with open(ARCHIVO_NOTAS, "r") as f:
        for linea in f:
            if "APROBADO" in linea:
                aprobados += 1
            else:
                reprobados += 1
                
    print(f"Aprobados: {aprobados}")
    print(f"Reprobados: {reprobados}")

# Ejecución principal
if __name__ == "__main__":
    registrar_calificaciones("Ana", 8, 9, 10)
    registrar_calificaciones("Luis", 5, 6, 4)
    registrar_calificaciones("Carlos", 7, 8, 6)
    
    listar_registros()
    mostrar_estadisticas()