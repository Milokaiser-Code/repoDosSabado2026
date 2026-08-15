#caso estudio 1

#Necesitamos implementar un ciclo que permita el registro de 5 estudiantes
#cada estudiante debe suministrar su nombre, correo y contraseña

integrantes = []
for i in range(5):
    integrante = {
        "nombre": input(" ☺️Ingrese el nombre del estudiante: "),
        "correo": input(" ✉️Ingrese el correo del estudiante: "),
        "contraseña": input(" 🔑Ingrese la contraseña del estudiante: ")
    }
    integrantes.append(integrante)
print(integrantes)