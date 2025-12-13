<div align="center">

# SHEPHERD
### Sistema de Inteligencia de Seguimiento 

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg?style=for-the-badge)
![Status](https://img.shields.io/badge/status-En_Desarrollo-orange.svg?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B.svg?style=for-the-badge&logo=streamlit&logoColor=white)

**Misión:** Transformar datos en cuidado real. Que ninguna *lamb* se pierda.

[Ver Documentación Técnica](#arquitectura-de-software) • [Reportar Bug](https://github.com/) • [Solicitar Feature](https://github.com/)

</div>

---

## 1.  Visión y Alcance

### 📋 Ficha Técnica
| Rol | Responsable | Fecha |
| :--- | :--- | :--- |
| **Autor** | Luis Alberto (Ingeniero de Datos & Lead Dev) | Dic 2025 |
| **Tipo** | Aplicación Web Progresiva (PWA) | MVP |

###  Definición del Problema
El seguimiento manual actual genera "ceguera de datos".
> **El problema real:** *El tiempo dedicado a tomar lista (40s/persona) roba tiempo de ministración, y no nos damos cuenta cuando alguien deja de venir hasta que es demasiado tarde.*

###  Propósito del Sistema
**SHEPHERD** no es solo una lista de asistencia, es **Inteligencia de Seguimiento**.

* **Misión Técnica:** Reducir registro a **< 3 segundos** por persona.
* **Misión Espiritual:** Alertas en tiempo real para activar el cuidado pastoral.

---

## 2. ⚙️ Requerimientos del Sistema

### 2.1 Requerimientos Funcionales (Core)

| ID | Módulo | Descripción |
| :--- | :--- | :--- |
| `RF-01` | **Contexto** | Configuración única de evento/región al inicio (sin repetir datos). |
| `RF-02` | **Búsqueda** | Motor híbrido: busca por nombre completo o iniciales (ej: `ls` = Luis Sandoval). |
| `RF-03` | **One-Tap** | Registro asíncrono. Un toque = guardado en nube. |
| `RF-04` | **Riesgo** | **Churn Prediction:** Si `Faltas ≥ 3` → 🔴 **ALERTA ROJA**. |
| `RF-05` | **Justificar** | Submenú obligatorio para causas: *Enfermedad, Trabajo, Viaje*. |

### 2.2 Requerimientos No Funcionales (KPIs)

-  **Latencia:** Búsqueda en caché local **< 100 ms**.
-  **Concurrencia:** Soporte para **10+ líderes** escribiendo simultáneamente.
-  **Mobile-First:** Botones grandes (min 48px), sin ruido visual.
-  **Persistencia:** Google Sheets API (MVP) -> SQL (Futuro).

---

## 3.  Arquitectura de Software

Utilizamos un patrón **MVC (Modelo-Vista-Controlador)** para garantizar orden y escalabilidad.

###  Stack Tecnológico
* **Frontend:** `Python` + `Streamlit` (CSS Custom).
* **Backend:** `Python 3.10+` (Lógica de Negocio).
* **Data:** `Pandas` (Memoria) + `Google Sheets API`.

###  Diagrama de Flujo de Datos
```mermaid
graph TD;
    A[📱 CLIENTE Móvil] -->|Interacción| B( VISTA UI/UX);
    B --> |Renderiza| C{⚙️ CONTROLADOR};
    C --> |¿Es Búsqueda?| D[Servicio de Datos];
    C --> |¿Es Registro?| D;
    D --> |API Request| E[(☁️ Google Sheets)];
    E -.-> |Sync| D;
