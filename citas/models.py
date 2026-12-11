class CitaVeterinaria:
    def __init__(self, mascota, propietario, fecha, vacuna=None):
        self.mascota = mascota
        self.propietario = propietario
        self.fecha = fecha
        self.vacuna = vacuna

    def resumen(self):
        detalle = self.vacuna if self.vacuna else "Consulta general"
        return f"Cita: {self.mascota} ({self.propietario}) - {self.fecha} | {detalle}"

if __name__ == "__main__":
    cita = CitaVeterinaria("Max", "Carlos Mendez", "2026-12-12", "Antirrabica")
    print(cita.resumen())
