# \# Sistema de Alerta de Proximidad para Ã“rdenes Judiciales de Alejamiento

#

# \## 1. DescripciÃ³n del proyecto

#

# Prototipo de un sistema de software orientado al registro y seguimiento simulado de personas protegidas, personas sujetas a restricciones y Ã³rdenes judiciales de alejamiento.

#

# El sistema permite gestionar informaciÃ³n simulada, configurar zonas y distancias de protecciÃ³n, registrar ubicaciones y visualizar informaciÃ³n geogrÃ¡fica mediante un mapa interactivo.

#

# El proyecto tiene fines acadÃ©micos y utiliza datos y ubicaciones simuladas.

#

# \## 2. Objetivo del proyecto

#

# Desarrollar un prototipo funcional que permita representar la gestiÃ³n de Ã³rdenes judiciales de alejamiento y visualizar ubicaciones simuladas de personas protegidas y restringidas, como apoyo a la identificaciÃ³n de posibles situaciones de proximidad.

#

# \## 3. TecnologÃ­as utilizadas

#

# \- \*\*Backend:\*\* Python 3.13 y Flask.

# \- \*\*Base de datos:\*\* SQLite.

# \- \*\*API:\*\* REST con intercambio de informaciÃ³n JSON.

# \- \*\*Frontend:\*\* HTML, CSS y JavaScript.

# \- \*\*Mapa:\*\* Leaflet y OpenStreetMap.

# \- \*\*Pruebas:\*\* pruebas automatizadas de integraciÃ³n y pruebas manuales.

# \- \*\*GestiÃ³n del proyecto:\*\* Jira.

# \- \*\*Control de versiones:\*\* Git y GitHub.

#

# \## 4. Funcionalidades implementadas

#

# El prototipo cuenta con las siguientes funcionalidades:

#

# \- Registro y consulta de personas protegidas.

# \- Registro y consulta de personas sujetas a restricciones.

# \- CreaciÃ³n, consulta y actualizaciÃ³n de Ã³rdenes de alejamiento simuladas.

# \- GestiÃ³n del estado de las Ã³rdenes.

# \- Registro de zonas de protecciÃ³n simuladas.

# \- ConfiguraciÃ³n y almacenamiento de distancias de alerta.

# \- Registro y consulta de ubicaciones simuladas.

# \- VisualizaciÃ³n de ubicaciones y zonas en un mapa interactivo.

# \- Consulta e integraciÃ³n de informaciÃ³n entre el frontend y el backend.

#

# \## 5. Resultados de las pruebas

#

# Se documentaron \*\*13 de 13 pruebas automatizadas de integraciÃ³n satisfactorias\*\*.

#

# TambiÃ©n se realizaron pruebas manuales de las funcionalidades principales del frontend, incluyendo el registro y consulta de informaciÃ³n, la gestiÃ³n de Ã³rdenes y la visualizaciÃ³n de ubicaciones en el mapa.

#

# Las evidencias de las pruebas se encuentran en la carpeta `docs`.

#

# \## 6. Funcionalidades pendientes y limitaciones

#

# El prototipo presenta las siguientes limitaciones que deben tenerse en cuenta:

#

# \- No cuenta con un motor automÃ¡tico que genere alertas cuando las personas se aproximan.

# \- Las distancias de alerta se configuran y almacenan, pero todavÃ­a no se utilizan para generar alertas automÃ¡ticas.

# \- No se ha implementado autenticaciÃ³n ni autorizaciÃ³n de usuarios.

# \- Las zonas de protecciÃ³n se representan mediante puntos geogrÃ¡ficos y no mediante polÃ­gonos o Ã¡reas delimitadas.

# \- La consulta de Ã³rdenes no dispone de filtros avanzados implementados en el servidor.

# \- La visualizaciÃ³n del mapa requiere conexiÃ³n a Internet para cargar los recursos externos de Leaflet y OpenStreetMap.

#

# Estas funcionalidades podrÃ¡n desarrollarse en futuras etapas del proyecto.

#

# \## 7. EjecuciÃ³n local

#

# \### Requisitos

#

# \- Python 3.13.

# \- pip.

# \- Navegador web.

# \- ConexiÃ³n a Internet para cargar los recursos del mapa.

#

# \### Ejecutar el backend

#

# Desde una terminal:

#

# ```powershell

# cd backend

# python -m pip install -r requirements.txt

# python run.py

# ```

#

# El backend estarÃ¡ disponible en:

#

# `http://127.0.0.1:5000/api`

#

# \### Ejecutar el frontend

#

# Abrir una segunda terminal:

#

# ```powershell

# cd frontend

# python -m http.server 8080

# ```

#

# Abrir en el navegador:

#

# `http://localhost:8080`

#

# Es necesario mantener ambas terminales abiertas mientras se utiliza el prototipo.

#

# \## 8. Estructura del repositorio

#

# ```text

# sistema-alerta-proximidad-ordenes-judiciales/

# â”‚

# â”œâ”€â”€ backend/       # API REST y lÃ³gica del sistema

# â”œâ”€â”€ frontend/      # Interfaz web y mapa interactivo

# â”œâ”€â”€ docs/          # DocumentaciÃ³n y evidencias

# â”œâ”€â”€ scripts/       # Scripts auxiliares

# â”œâ”€â”€ tests/         # Pruebas del proyecto

# â”œâ”€â”€ README.md

# â””â”€â”€ pytest.ini

# ```

#

# \## 9. GestiÃ³n del Sprint 1

#

# El Sprint 1 contemplÃ³ 10 historias de usuario, equivalentes a 74 puntos de historia.

#

# \- Historias comprometidas: 10.

# \- Historias terminadas: 10.

# \- Puntos comprometidos: 74.

# \- Puntos completados: 74.

#

# La sÃ­ntesis del Sprint, con sus resultados, dificultades y conclusiones de retrospectiva, se encuentra en:

#

# \[`docs/sintesis-sprint-1.md`](docs/sintesis-sprint-1.md)

#

# \## 10. Alcance acadÃ©mico

#

# Este proyecto corresponde a un prototipo acadÃ©mico. No constituye un sistema de monitoreo judicial real ni utiliza informaciÃ³n personal o ubicaciones reales de personas.

#

# Su propÃ³sito es demostrar la integraciÃ³n de una aplicaciÃ³n web, una API REST, una base de datos y un mapa interactivo mediante informaciÃ³n simulada.