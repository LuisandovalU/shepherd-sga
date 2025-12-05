from models import DataProvider, Sheep
from typing import List, Optional

class AttendanceManager:
    def __init__(self):
        self.data_provider = DataProvider()
        self.current_sheep: Optional[Sheep] = None

    def get_all_sheep(self) -> List[Sheep]:
        return self.data_provider.get_all_sheep()

    def search_sheep(self, query: str) -> List[Sheep]:
        """
        Search for sheep by name or initials.
        RF-02: Búsqueda Híbrida Inteligente.
        """
        query = query.lower().strip()
        all_sheep = self.get_all_sheep()
        results = []

        for sheep in all_sheep:
            # Match by full name
            if query in sheep.nombre.lower():
                results.append(sheep)
                continue
            
            # Match by initials (e.g., 'ls' -> 'Luis Sandoval')
            initials = "".join([word[0] for word in sheep.nombre.split()]).lower()
            if query == initials:
                results.append(sheep)

        return results

    def check_in(self, sheep_id: int, nombre: str, evento: str) -> bool:
        """RF-03: Registro 'One-Tap' (Presente)"""
        return self.data_provider.register_attendance(
            sheep_id=sheep_id,
            nombre=nombre,
            evento=evento,
            estado="Presente"
        )

    def register_absence(self, sheep_id: int, nombre: str, evento: str, justificacion: Optional[str] = None) -> bool:
        """RF-03: Registro 'One-Tap' (Falta/Justificación)"""
        estado = "Justificada" if justificacion else "Falta"
        return self.data_provider.register_attendance(
            sheep_id=sheep_id,
            nombre=nombre,
            evento=evento,
            estado=estado,
            justificacion=justificacion
        )

    def calculate_risk(self, sheep: Sheep) -> bool:
        """
        RF-04: Detección de Abandono.
        Simple logic: if racha_asistencia is 0 (meaning they missed last time) 
        AND they are already flagged or have low attendance, mark risk.
        For MVP, we just return the stored flag.
        """
        return sheep.riesgo_abandono
