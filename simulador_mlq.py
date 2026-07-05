from proceso import Proceso

class SimuladorMLQ:
    def __init__(self, procesos):
        self.procesos = procesos
        self.q1_rr3 = []        # Cola 1: Alta prioridad - RR con Q=3
        self.q2_rr5 = []        # Cola 2: Prioridad media - RR con Q=5
        self.q3_priority = []   # Cola 3: Baja prioridad - Por Prioridad fija
        self.tiempo_actual = 0.0

    def ejecutar_simulacion(self):
        # 1. Ordenar una vez al principio
        self.procesos.sort(key=lambda p: p.at)
        index_proceso = 0
        total_procesos = len(self.procesos)
        
        # 2. Usar variable booleana para control del bucle
        while True:
            # Admitir procesos que han llegado
            while index_proceso < total_procesos and self.procesos[index_proceso].at <= self.tiempo_actual:
                p = self.procesos[index_proceso]
                self._admitir_en_cola(p)
                index_proceso += 1

            # Despachar
            if self.q1_rr3:
                self._ejecutar_round_robin(self.q1_rr3, quantum=3.0)
            elif self.q2_rr5:
                self._ejecutar_round_robin(self.q2_rr5, quantum=5.0)
            elif self.q3_priority:
                self._ejecutar_priority()
            else:
                # Nada en colas pero faltan procesos por llegar
                if index_proceso < total_procesos:
                    self.tiempo_actual = self.procesos[index_proceso].at
                    continue
                else:
                    # No hay nada en colas ni procesos se termina
                    break

            # Verifica si todos terminaron
            if all(p.tiempo_restante <= 0 for p in self.procesos):
                break
                
        self._finalizar_procesos()

    def _admitir_en_cola(self, proceso):
        if proceso.q == 1:
            self.q1_rr3.append(proceso)
        elif proceso.q == 2:
            self.q2_rr5.append(proceso)
        elif proceso.q == 3:
            self.q3_priority.append(proceso)

    def _ejecutar_round_robin(self, cola, quantum):
        p = cola.pop(0)
        p.registrar_respuesta(self.tiempo_actual)

        tiempo_ejecucion = min(p.tiempo_restante, quantum)
        self.tiempo_actual += tiempo_ejecucion
        p.tiempo_restante -= tiempo_ejecucion

        if p.tiempo_restante > 0:
            cola.append(p) 
        else:
            p.ct = self.tiempo_actual

    def _ejecutar_priority(self):
        # Mayor número de prioridad corre primero 
        self.q3_priority.sort(key=lambda p: p.prioridad, reverse=True)
        p = self.q3_priority.pop(0)
        p.registrar_respuesta(self.tiempo_actual)

        # se ejecuta de forma no-expropiativa hasta finalizar
        self.tiempo_actual += p.tiempo_restante
        p.tiempo_restante = 0
        p.ct = self.tiempo_actual

    def _finalizar_procesos(self):
        for p in self.procesos:
            p.calcular_metricas_finales()