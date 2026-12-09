# Recuperatorio práctico - Terminal de Expedición Espacial
# Nombre y apellido:
# Curso:
#
# IMPORTANTE:
# Resolver el programa siguiendo las etapas indicadas en el README.md.
# Realizar los commits y push cuando se indique.
#
# No borrar estos comentarios.


# =========================
# ETAPA 1 - INICIO
# =========================

# Crear las variables necesarias.
# Crear las listas de destinos y costos.
# Pedir el nombre del piloto.


# =========================
# ETAPA 2 - NAVEGACIÓN
# =========================

# Mostrar el menú y procesar la opción seleccionada.
# Utilizar las listas para obtener destino y costo.


# =========================
# ETAPA 3 - CICLO PRINCIPAL
# =========================

# Modificar el programa para que continúe funcionando
# hasta que el usuario decida finalizar la expedición.


# =========================
# ETAPA 4 - ESTADO Y RESUMEN
# =========================

# Mostrar el estado de la nave.
# Recorrer las listas con un for para mostrar destinos y costos.


print ("TERMINAL DE EXPLORACION ESPACIAL")
a = "iker"#input ("pon tu nombre")
print ("el nombre del piloto es:", a)
print ("bienvenido/a:",a )
destinos = ["luna","marte","saturno"]
valor_de_cada_viaje = [20,35,50]
combustible = 45
print  ("cantidad de combustible:",combustible)



print (destinos)
print (valor_de_cada_viaje)

print("1. luna")
print("2. marte ")
print("3. saturno")
opcion = int(input("Elegí una opción: "))-1

print("Seleccionaste ir a",destinos[opcion],"te cuesta",valor_de_cada_viaje[opcion])
gasto = valor_de_cada_viaje[opcion]



if(gasto>combustible):
   print ("si el combustible es menor no se puede viajar")
else: 
   print("se puede viajar")   
   combustible = combustible-gasto
   print ("el combustible que queda es:",combustible)