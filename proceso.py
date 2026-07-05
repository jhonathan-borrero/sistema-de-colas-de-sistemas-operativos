class Proceso:
    def __init__(self, etiqueta, bt, at, q, prioridad):
        self.etiqueta = str(etiqueta)
        self.bt = float(bt)        # Burst Time (Tiempo total requerido)
        self.at = float(at)        # Arrival Time (Tiempo de llegada)
        self.q = int(q)            # Queue (Cola asignada)
        self.prioridad = int(prioridad) # Prioridad interna
        
        # variables de estado del ciclo de vida
        self.tiempo_restante = self.bt
        self.ct = 0.0              # Completion Time
        self.wt = 0.0              # Waiting Time
        self.tat = 0.0             # TurnAround Time
        self.rt = -1.0             # Response Time
        self.primera_ejecucion = True

    def registrar_respuesta(self, tiempo_actual):
        """Registra el tiempo de respuesta en la primera ejecución."""
        if self.primera_ejecucion:
            self.rt = tiempo_actual - self.at
            self.primera_ejecucion = False

    def calcular_metricas_finales(self):
        """Aplica las fórmulas estándar del SO una vez finalizado."""
        self.tat = self.ct - self.at
        self.wt = self.tat - self.bt