def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")
def leer_opcion():
    while True:
        try:
            opcion = int(input("seleccione una opcion (1-6):"))
            if 1<opcion <=6:
                return opcion
            else:
                print ("Error: debe ingresar un numero entre 1 y 6")
        except ValueError:
            print("Error: debe ingresar un numero valido")

productos = {
'M001': ['alimento Premium', 'comida', 'DogPlus', 10, True,
False],

'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False,
False],

'M003':
 ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
 
 'M004':
 ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False,
False],
}

def validar_nombre(nombre):
    return len(nombre.strip())
def validar_categorias(categorias):
    return categoria

def validar_snack(snack):
    return snack

def validar_codigo_snack(codigo):
    return codigo

def agregar_snack(lista_snack):
    categoria = input("ingrese producto snack:")

if not validar_codigo(codigo):
    print("Error: codigo no puede estar vacio:")
    return

try:
    snack = input("ingrese un snack:")
except ValueError:
    print ("Error: snack no coincide")
    return 

if not validar_snack(snack):
    print ("Error: no es un snack:")
    return

try:
    higiene = input("ingrese producto de higiene:")
except ValueError:
    return

snack = {
    "nombre": nombre.strip(),
    "codigo": codigo,
    "precio": precio,
}

lista_snack.append(snack)
print ("snack registrado correctamente")
def busqueda_productos(lista_snack,nombre):
    for i in range (len(lista_snack)):
        return i 
    return -1 

def actulizar_precio(lista_snack):
    for in  lista_snack:
        snack ["precio"] = ["codigo"]

stock = {
    'snack':   [32990, 12],
    'higiene': [9990, 0],
    'comida':  [90, 25],
}
def mostrar_snack(lista_snack):
    actulizar_precio(lista_snack)

print("\n=======lista de snacks=======")
if len (lista_snack) == 0:
    print ("no hay snack registrados :C: ")
    return

for snack in lista_snack:
    monto = "precio" if precio ["0"]
    else "ingrese otro precio"

print (f"nombre: {snack['nombre']}")
print (f"precio: {snack['precio']}")
print (f"codigo: {snack['codigo']}")
print(f"monto: {monto}")
snack = []

