## **Sistema de Alerta de Proximidad para Órdenes Judiciales de Alejamiento**

## 1. Descripción del proyecto

Prototipo de un sistema de software orientado al registro y seguimiento simulado de personas protegidas, personas sujetas a restricciones y órdenes judiciales de alejamiento.

El sistema permite gestionar información simulada, configurar zonas y distancias de protección, registrar ubicaciones y visualizar información geográfica mediante un mapa interactivo.

El proyecto tiene fines académicos y utiliza datos y ubicaciones simuladas.

## 2. Objetivo del proyecto

Desarrollar un prototipo funcional que permita representar la gestión de órdenes judiciales de alejamiento y visualizar ubicaciones simuladas de personas protegidas y restringidas, como apoyo a la identificación de posibles situaciones de proximidad.

## 3. Tecnologías utilizadas

- Python 3.13
- Flask 3.1
- SQLite
- API REST
- JSON
- HTML5
- CSS3
- JavaScript
- Leaflet
- OpenStreetMap
- Git y GitHub
- Jira para la gestión del proyecto

## 4. Funcionalidades implementadas

- Registro, consulta, actualización y eliminación de personas.
- Gestión de personas protegidas y personas sujetas a restricciones.
- Creación y actualización de órdenes judiciales simuladas.
- Actualización del estado de las órdenes.
- Registro y gestión de zonas de protección.
- Configuración y almacenamiento de distancias de alerta.
- Registro de ubicaciones simuladas.
- Visualización de ubicaciones mediante un mapa interactivo.
- Integración entre el frontend y el backend mediante una API REST.

## 5. Pruebas realizadas

Se realizaron pruebas de integración y pruebas manuales de las funcionalidades del prototipo.

**Resultados:**
- 13 de 13 pruebas automatizadas de integración aprobadas.
- Pruebas manuales de las funcionalidades de la interfaz.
- Verificación de la comunicación entre el frontend y el backend.
- Comprobación de las operaciones de gestión de información.

## 6. Funcionalidades pendientes y limitaciones

El prototipo tiene algunas funcionalidades que no fueron desarrolladas durante el alcance del Sprint 1:

- No cuenta con un motor automático que genere alertas cuando una persona se encuentre cerca de otra.
- Las distancias de alerta se almacenan, pero todavía no se utilizan para generar alertas automáticas.
- No cuenta con autenticación ni autorización de usuarios.
- Las zonas se representan mediante puntos y no mediante polígonos o áreas geográficas.
- La búsqueda de órdenes no dispone de filtros avanzados implementados en el servidor.
- El mapa requiere conexión a Internet para cargar los recursos de Leaflet y OpenStreetMap.

Estas limitaciones se reconocen como oportunidades de mejora para futuras etapas del proyecto.

## 7. Instalación y ejecución

### Requisitos

- Python 3.13 instalado.
- Conexión a Internet para visualizar el mapa.

### Ejecutar el backend

Abrir una terminal y ejecutar:

```powershell
cd backend
python -m pip install -r requirements.txt
python run.py
```

El backend estará disponible en:

http://127.0.0.1:5000/api

### Ejecutar el frontend

Abrir una segunda terminal y ejecutar:

```powershell
cd frontend
python -m http.server 8080
```

Abrir el navegador en:

http://localhost:8080

## 8. Estructura del proyecto

```text
sistema-alerta-proximidad-ordenes-judiciales/
│
├── backend/
│   ├── run.py
│   └── ...
│
├── frontend/
│   ├── index.html
│   ├── css/
│   └── js/
│
├── docs/
│   └── sintesis-sprint-1.md
│
├── scripts/
├── tests/
└── README.md
```

## 9. Gestión del proyecto - Sprint 1

Durante el Sprint 1 se trabajó en el desarrollo e integración de las funcionalidades principales del prototipo.

- Historias de usuario comprometidas: 10.
- Historias de usuario completadas: 10.
- Puntos de historia comprometidos: 74.
- Puntos de historia completados: 74.

La síntesis del Sprint 1, con sus resultados, dificultades y retrospectiva, se encuentra en:

`docs/sintesis-sprint-1.md`

## 10. Alcance académico

Este proyecto es un prototipo académico. Utiliza información, personas y ubicaciones simuladas, por lo que no constituye un sistema de vigilancia real ni debe utilizarse para tomar decisiones judiciales o de seguridad.

El desarrollo representa una primera etapa funcional sobre la cual se pueden implementar nuevas características en futuras versiones.

---

**Integrantes:**

- Marlon Mosquera
- Maria Fernanda Gomez
- Daniel Alejandro Marulanda

**Repositorio:** https://github.com/danielmarulandalvarez02/sistema-alerta-proximidad-ordenes-judiciales
