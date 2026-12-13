

\# Entrega del Backend – Integrante 2

\## Sistema de Alerta de Proximidad para Órdenes Judiciales



\### 1. Objetivo



Entregar al Integrante 3 las rutas de la API necesarias para conectar el frontend con el backend y visualizar los datos simulados del prototipo.



\### 2. Tecnologías utilizadas



\- Python 3.

\- Flask.

\- SQLite.

\- API REST.

\- JSON para intercambio de información.



\### 3. Dirección del servidor



Durante las pruebas locales:



http://127.0.0.1:5000



\### 4. Endpoints disponibles



| Método | Ruta | Función |

|---|---|---|

| GET | /api/personas-protegidas | Consultar personas protegidas |

| POST | /api/personas-protegidas | Registrar persona protegida |

| GET | /api/personas-restringidas | Consultar personas restringidas |

| POST | /api/personas-restringidas | Registrar persona restringida |

| GET | /api/ordenes | Consultar órdenes |

| GET | /api/ordenes/{id} | Consultar una orden |

| POST | /api/ordenes | Crear orden |

| PUT | /api/ordenes/{id} | Actualizar orden |

| PATCH | /api/ordenes/{id}/estado | Cambiar estado |

| GET | /api/zonas | Consultar zonas de protección |

| POST | /api/zonas | Registrar zona |

| GET | /api/zonas/{id} | Consultar una zona |

| GET | /api/zonas/{id}/distancia | Consultar distancia de alerta |

| PUT | /api/zonas/{id}/distancia | Configurar distancia |

| GET | /api/ubicaciones | Consultar ubicaciones simuladas |

| POST | /api/ubicaciones | Registrar ubicación simulada |

| GET | /api/ubicaciones/{id} | Consultar una ubicación |



\### 5. Endpoints necesarios para el mapa (SCRUM-23)



El frontend debe utilizar principalmente:



\*\*Consultar ubicaciones:\*\*



GET /api/ubicaciones



Ejemplo de respuesta:



```json

\[

&#x20; {

&#x20;   "id": 1,

&#x20;   "persona\_id": 1,

&#x20;   "nombres": "Persona",

&#x20;   "apellidos": "Restringida",

&#x20;   "latitud": 12.3456,

&#x20;   "longitud": -45.6789,

&#x20;   "fecha\_hora": "2026-12-12T10:30:00"

&#x20; }

]

```



\*\*Consultar zonas de protección:\*\*



GET /api/zonas



Ejemplo de respuesta:



```json

\[

&#x20; {

&#x20;   "id": 1,

&#x20;   "nombre": "Zona de protección ficticia",

&#x20;   "latitud": 5.0689,

&#x20;   "longitud": -75.5174,

&#x20;   "orden\_id": 1,

&#x20;   "codigo\_orden": "ORD-4103DD7D"

&#x20; }

]

```



\### 6. Recomendaciones para el frontend



1\. Consultar las ubicaciones mediante GET /api/ubicaciones.

2\. Consultar las zonas mediante GET /api/zonas.

3\. Representar cada ubicación con un marcador utilizando su latitud y longitud.

4\. Representar cada zona según las coordenadas registradas.

5\. Mostrar información asociada al seleccionar un marcador.

6\. Informar al usuario cuando el mapa o la consulta de datos no puedan cargarse.



\*\*Importante:\*\* actualmente las zonas están almacenadas como puntos geográficos. Si se requiere representar áreas delimitadas mediante polígonos o círculos, debe acordarse cómo hacerlo con el equipo.



\### 7. Respuestas HTTP utilizadas



\- 200: consulta o actualización exitosa.

\- 201: registro creado correctamente.

\- 400: datos incompletos o inválidos.

\- 404: recurso no encontrado.

\- 409: registro duplicado.



\### 8. Consideraciones



\- Los datos utilizados son simulados.

\- La base de datos utilizada es SQLite.

\- El servidor debe estar ejecutándose para recibir solicitudes.

\- La dirección 127.0.0.1 funciona para pruebas en el mismo equipo. Si el frontend se ejecuta en otro equipo, se debe configurar la dirección IP accesible del servidor y permitir la conexión.

\- La autenticación y autorización de usuarios todavía no están implementadas.

\- La API entrega datos para el mapa, pero la visualización gráfica corresponde al frontend.



\### 9. Estado de las pruebas



Se realizaron pruebas funcionales de las historias SCRUM-13, SCRUM-14, SCRUM-16, SCRUM-17, SCRUM-18, SCRUM-20, SCRUM-21 y SCRUM-22.



Las pruebas ejecutadas para SCRUM-22 finalizaron exitosamente.



Las consultas de ubicaciones y zonas de SCRUM-23 respondieron con código HTTP 200.



Quedan pendientes las pruebas de persistencia después de reiniciar el servidor y la integración del frontend.



\---



\*\*Responsable:\*\* Integrante 2 – Backend.




## 10. Instrucciones para continuar el desarrollo

El Integrante 3 puede clonar el repositorio y desarrollar el frontend de manera independiente.

Para descargar el proyecto:

    git clone https://github.com/danielmarulandalvarez02/sistema-alerta-proximidad-ordenes-judiciales.git

Para instalar las dependencias del backend:

    cd sistema-alerta-proximidad-ordenes-judiciales/backend
    python -m pip install -r requirements.txt

Para iniciar el servidor:

    python run.py

La API utiliza el puerto 5000.

Para las pruebas locales, la dirección base es:

    http://127.0.0.1:5000/api

La integración y las pruebas de comunicación entre frontend y backend quedan pendientes de realizar en un entorno donde ambos componentes puedan ejecutarse y comunicarse.

El frontend puede avanzar utilizando datos simulados mientras se prepara dicha integración.

