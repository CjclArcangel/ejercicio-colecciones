estudiantes = {} 

estudiantes["Ana García"]   = 9.5
estudiantes["Carlos López"] = 7.0
estudiantes["María Torres"] = 8.3

print("Estudiantes agregados correctamente.\n")

print("=== LISTA DE ESTUDIANTES ===")
for nombre, nota in estudiantes.items():
    print(f"  {nombre}: {nota}")
print()

buscar = "Carlos López"
if buscar in estudiantes:
    print(f"Estudiante encontrado: {buscar}, Nota: {estudiantes[buscar]}")
else:
    print(f"'{buscar}' no está en la lista.")
print()

eliminar = "María Torres"
del estudiantes[eliminar]
print(f"Estudiante '{eliminar}' eliminado.\n")

print("=== ESTUDIANTES ACTUALIZADOS ===")
for nombre, nota in estudiantes.items():
    print(f"  {nombre}: {nota}")
    