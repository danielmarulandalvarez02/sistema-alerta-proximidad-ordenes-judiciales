# Resultado de pruebas de integración (automáticas)

- **Fecha:** 2026-12-13 19:31:45
- **API probada:** http://127.0.0.1:5000/api
- **Resultado:** 13 de 13 pruebas aprobadas
- **Datos:** ficticios, con sufijo único 20261213193142

| # | Prueba | Resultado |
|---|---|---|
| 1 | Consultar personas protegidas y restringidas | OK |
| 2 | Registrar una persona de prueba | OK |
| 3 | Consultar las órdenes existentes | OK |
| 4 | Crear una orden utilizando personas registradas | OK |
| 5 | Actualizar la información de una orden | OK |
| 6 | Cambiar el estado de una orden | OK |
| 7 | Registrar una zona de protección | OK |
| 8 | Configurar la distancia de alerta | OK |
| 9 | Registrar una ubicación simulada | OK |
| 10 | La ubicación aparece en los datos del mapa (GET /ubicaciones) | OK |
| 11 | La zona aparece en los datos del mapa (GET /zonas) | OK |
| 12 | Los datos mostrados corresponden a los almacenados | OK |
| 13 | Manejo de errores: datos inválidos y API sin respuesta | OK |

## Detalle

### 1. Consultar personas protegidas y restringidas — OK
- GET /personas-protegidas -> HTTP 200 (esperado 200)
- 2 persona(s) protegidas
- GET /personas-restringidas -> HTTP 200 (esperado 200)
- 2 persona(s) restringidas

### 2. Registrar una persona de prueba — OK
- POST /personas-protegidas -> HTTP 201 (esperado 201)
- POST /personas-restringidas -> HTTP 201 (esperado 201)
- POST persona con identificación repetida -> HTTP 409 (esperado 409)

### 3. Consultar las órdenes existentes — OK
- GET /ordenes -> HTTP 200 (esperado 200)
- 2 orden(es)

### 4. Crear una orden utilizando personas registradas — OK
- POST /ordenes -> HTTP 201 (esperado 201)
- GET /ordenes/{id} -> HTTP 200 (esperado 200)

### 5. Actualizar la información de una orden — OK
- PUT /ordenes/{id} -> HTTP 200 (esperado 200)
- Cambios verificados con GET /ordenes/{id}

### 6. Cambiar el estado de una orden — OK
- PATCH estado -> SUSPENDIDA -> HTTP 200 (esperado 200)
- PATCH estado -> ACTIVA -> HTTP 200 (esperado 200)

### 7. Registrar una zona de protección — OK
- POST /zonas -> HTTP 201 (esperado 201)

### 8. Configurar la distancia de alerta — OK
- PUT /zonas/{id}/distancia -> HTTP 200 (esperado 200)
- GET /zonas/{id}/distancia -> HTTP 200 (esperado 200)

### 9. Registrar una ubicación simulada — OK
- POST /ubicaciones -> HTTP 201 (esperado 201)

### 10. La ubicación aparece en los datos del mapa (GET /ubicaciones) — OK
- GET /ubicaciones -> HTTP 200 (esperado 200)
- Campos requeridos por el mapa presentes

### 11. La zona aparece en los datos del mapa (GET /zonas) — OK
- GET /zonas -> HTTP 200 (esperado 200)
- Campos requeridos por el mapa presentes

### 12. Los datos mostrados corresponden a los almacenados — OK
- Coordenadas, persona y orden coinciden con lo registrado

### 13. Manejo de errores: datos inválidos y API sin respuesta — OK
- persona sin identificación -> HTTP 400 (esperado 400)
- orden con ID como texto -> HTTP 400 (esperado 400)
- orden con fecha fin < inicio -> HTTP 400 (esperado 400)
- estado no permitido -> HTTP 400 (esperado 400)
- orden inexistente -> HTTP 404 (esperado 404)
- latitud fuera de rango -> HTTP 400 (esperado 400)
- distancia igual a cero -> HTTP 400 (esperado 400)
- fecha con formato inválido -> HTTP 400 (esperado 400)
- persona restringida inexistente -> HTTP 404 (esperado 404)
- API sin respuesta (puerto cerrado) detectada sin bloquear -> HTTP 0 (esperado 0)
