import pandas as pd
import os
from datetime import datetime
from typing import List, Optional

# --- CONSTANTS ---
DATA_DIR = "data"
MIEMBROS_FILE = os.path.join(DATA_DIR, "miembros.csv")
ASISTENCIA_FILE = os.path.join(DATA_DIR, "asistencia.csv")

class Sheep:
    def __init__(self, id: int, nombre: str, region: str, racha_asistencia: int, riesgo_abandono: bool):
        self.id = id
        self.nombre = nombre
        self.region = region
        self.racha_asistencia = racha_asistencia
        self.riesgo_abandono = riesgo_abandono

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "region": self.region,
            "racha_asistencia": self.racha_asistencia,
            "riesgo_abandono": self.riesgo_abandono
        }

class DataProvider:
    def __init__(self):
        self._ensure_data_files()

    def _ensure_data_files(self):
        """Ensures data files exist with correct headers."""
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
        
        if not os.path.exists(MIEMBROS_FILE):
            df = pd.DataFrame(columns=["id", "nombre", "region", "racha_asistencia", "riesgo_abandono"])
            df.to_csv(MIEMBROS_FILE, index=False)

        if not os.path.exists(ASISTENCIA_FILE):
            df = pd.DataFrame(columns=["fecha", "evento", "id_miembro", "nombre", "estado", "justificacion"])
            df.to_csv(ASISTENCIA_FILE, index=False)

    def get_all_sheep(self) -> List[Sheep]:
        """Loads all sheep from CSV."""
        try:
            df = pd.read_csv(MIEMBROS_FILE)
            sheep_list = []
            for _, row in df.iterrows():
                sheep_list.append(Sheep(
                    id=row['id'],
                    nombre=row['nombre'],
                    region=row['region'],
                    racha_asistencia=row['racha_asistencia'],
                    riesgo_abandono=row['riesgo_abandono']
                ))
            return sheep_list
        except Exception as e:
            print(f"Error loading sheep: {e}")
            return []

    def register_attendance(self, sheep_id: int, nombre: str, evento: str, estado: str, justificacion: Optional[str] = None):
        """Registers attendance in the CSV."""
        new_record = {
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "evento": evento,
            "id_miembro": sheep_id,
            "nombre": nombre,
            "estado": estado,
            "justificacion": justificacion if justificacion else ""
        }
        
        try:
            df = pd.read_csv(ASISTENCIA_FILE)
            new_df = pd.DataFrame([new_record])
            df = pd.concat([df, new_df], ignore_index=True)
            df.to_csv(ASISTENCIA_FILE, index=False)
            return True
        except Exception as e:
            print(f"Error saving attendance: {e}")
            return False
