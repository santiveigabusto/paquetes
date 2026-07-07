from clientes.busqueda import buscar_cliente_por_nombre

def main():
    cliente_a_buscar = input("Ingrese el nombre del cliente a buscar: ")

    resultado = buscar_cliente_por_nombre(cliente_a_buscar)
    
    if resultado is not None:
        print(f"☑️ Cliente encontrado: {resultado}")
    else:
        print("❌ Cliente no encontrado.")

main()