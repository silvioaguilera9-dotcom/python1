# Ingresar el sueldo de una persona, si supera los 80.000.000 mostrar un
# mensaje en pantalla indicando que debe abonar IRP.
# Sino mostrar el mensaje que la persona no debe abonar impuestos.

MONTOIRP = 80000000

sueldo = int(input("Ingrese cual es su sueldo mensual: "))

sueldoAnual = sueldo * 12

if sueldoAnual > MONTOIRP:
    print("Esta persona debe pagar impuestos")
else:
    print("La persona no debe abonar impuestos")
