def capturar_arreglo_estatico(tamano):
  
    arreglo = [0] * tamano
    print(f"--- Captura de Datos para Arreglo Estatico ({tamano} elementos) ---")
    for i in range(tamano):
        valor = int(input(f"Ingrese entero para la posicion [{i}]: "))
        arreglo[i] = valor
    return arreglo

def capturar_arreglo_dinamico():
    
    arreglo = []
    print("\n--- Captura de Datos para Arreglo Dinamico ---")
    print("(Escriba un numero negativo para dejar de ingresar datos)")
    while True:
        valor = int(input("Ingrese un numero entero: "))
        if valor < 0:
            break
        arreglo.append(valor)
    return arreglo

def mostrar_resultados(estatico, dinamico):
   
    print("\n" + "="*30)
    print("VALORES FINALES DEL ARREGLO ESTATICO:")
    print(estatico)
    
    print("\nVALORES FINALES DEL ARREGLO DINaMICO:")
    if dinamico:
        print(dinamico)
    else:
        print("El arreglo dinamico esta vacio.")
    print("="*30)

def main():
 
    TAMANO_FIJO = 8
    
  
    estatico = capturar_arreglo_estatico(TAMANO_FIJO)
    dinamico = capturar_arreglo_dinamico()
    
   
    mostrar_resultados(estatico, dinamico)

if __name__ == "__main__":
    main()
