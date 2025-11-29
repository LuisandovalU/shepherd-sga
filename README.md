# 🛡️ SHEPHERD: Sistema de Gestión de Almas (SGA)

![Status](https://img.shields.io/badge/Status-Prototipo-blue) ![Tech](https://img.shields.io/badge/Stack-Python%20|%20Streamlit-green)

> *"Sé diligente en conocer el estado de tus ovejas, y mira con atención por tus rebaños."* — Proverbios 27:23

## 📖 Descripción del Proyecto
Shepherd es una **Progressive Web App (PWA)** diseñada para digitalizar y optimizar el proceso de asistencia en comunidades eclesiásticas.
El problema actual es la falta de datos estructurados para la toma de decisiones pastorales (quién falta, por qué falta, retención de visitas). **Shepherd** soluciona esto transformando el pase de lista manual en un sistema de **Inteligencia de Negocios (BI)** pastoral.

---

## ⚙️ Requerimientos del Sistema

### ✅ Funcionales
1.  **Registro de Asistencia:** Formulario para capturar Nombre, Fecha, Evento y Estado (Asistió/Falta).
2.  **Gestión de Justificaciones:** Si el usuario falta, el sistema debe solicitar el motivo (Enfermedad, Trabajo, etc.).
3.  **Persistencia de Datos:** Almacenamiento local en base de datos plana (`asistencia.csv`).
4.  **Dashboard en Tiempo Real:** Visualización de métricas clave (Total Asistentes, Visitas Nuevas, Tasa de Ausencia).

### 🚀 No Funcionales
1.  **Diseño Mobile-First:** Interfaz optimizada para uso en smartphones (zona del pulgar).
2.  **Usabilidad:** UX intuitiva para usuarios no técnicos (ujieres/voluntarios).
3.  **Rendimiento:** Carga de interfaz en < 2 segundos.

---

## 📐 Arquitectura y Procesos (UML)

### 1. Diagrama de Casos de Uso
Describe quién interactúa con el sistema y qué puede hacer.

```mermaid
usecaseDiagram
    actor "Líder / Ujier" as Admin
    package "Sistema Shepherd" {
        usecase "Registrar Asistencia" as UC1
        usecase "Registrar Visita Nueva" as UC2
        usecase "Visualizar Métricas" as UC3
        usecase "Exportar Reporte CSV" as UC4
    }
    Admin --> UC1
    Admin --> UC2
    Admin --> UC3
    Admin --> UC4


    graph TD
    A[Inicio: Abrir App] --> B{¿Es usuario nuevo?}
    B -- Sí --> C[Ingresar Datos Completos]
    B -- No --> D[Seleccionar de Lista]
    C --> E[Seleccionar Estado]
    D --> E
    E --> F{¿Asistió?}
    F -- Sí --> G[Marcar Presente]
    F -- No --> H[Ingresar Motivo de Falta]
    G --> I[Guardar en CSV]
    H --> I
    I --> J[Actualizar Dashboard]
    J --> K[Fin]