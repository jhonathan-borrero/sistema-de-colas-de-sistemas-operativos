from proceso import Proceso

class GestorIO:
    @staticmethod
    def leer_archivo_entrada(ruta):
        procesos = []
        try:
            with open(ruta, mode='r', encoding='utf-8') as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if not linea or linea.startswith('#'):
                        continue
                    
                    partes = linea.split(';')
                    if len(partes) >= 5:
                        procesos.append(Proceso(
                            etiqueta=partes[0].strip(),
                            bt=partes[1].strip(),
                            at=partes[2].strip(),
                            q=partes[3].strip(),
                            prioridad=partes[4].strip()
                        ))
        except FileNotFoundError:
            print(f"Error crítico: Archivo no encontrado en '{ruta}'")
        return procesos

    @staticmethod
    def guardar_archivo_salida(ruta, procesos):
        if not procesos:
            return
        try:
            with open(ruta, mode='w', encoding='utf-8') as archivo:
                archivo.write("# etiqueta; BT; AT; Q; Pr; WT; CT; RT; TAT\n")
                
                sum_wt = sum_ct = sum_rt = sum_tat = 0.0
                for p in procesos:
                    archivo.write(f"{p.etiqueta}; {p.bt:.1f}; {p.at:.1f}; {p.q}; {p.prioridad}; "
                                  f"{p.wt:.1f}; {p.ct:.1f}; {p.rt:.1f}; {p.tat:.1f}\n")
                    sum_wt += p.wt
                    sum_ct += p.ct
                    sum_rt += p.rt
                    sum_tat += p.tat
                
                n = len(procesos)
                archivo.write(f"# WT={sum_wt/n:.2f}; CT={sum_ct/n:.2f}; RT={sum_rt/n:.2f}; TAT={sum_tat/n:.2f};\n")
        except IOError as e:
            print(f"Error de E/S al escribir resultados: {e}")