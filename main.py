from gestor_io import GestorIO # el nombre del archivo sea gestor_io.py
from simulador_mlq import SimuladorMLQ

def ejecutar_aplicacion():
    archivo_entrada = "mlq005.txt"
    archivo_salida = "salida_mlq005.txt"
    
    print("--- Cargando procesos ---")
    lista_procesos = GestorIO.leer_archivo_entrada(archivo_entrada)
    
    if lista_procesos:
        simulador = SimuladorMLQ(lista_procesos)
        simulador.ejecutar_simulacion()
        GestorIO.guardar_archivo_salida(archivo_salida, lista_procesos)
        print(f"Simulación lista. Revisa {archivo_salida}")
    else:
        print("No se encontraron procesos. Verifica el formato de mlq005.txt")

if __name__ == "__main__":
    ejecutar_aplicacion()