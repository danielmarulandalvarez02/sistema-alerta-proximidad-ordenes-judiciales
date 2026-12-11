# Casos de prueba – SCRUM-13

## 1. Información de la historia

**Código:** SCRUM-13

**Nombre:** Registrar personas protegidas.

**Historia de usuario:**

Como usuario autorizado, quiero registrar personas protegidas con un identificador único y los datos mínimos necesarios, para asociarlas correctamente a las órdenes de alejamiento simuladas.

## 2. Casos de prueba

### CP-01. Registro con datos válidos

- **Objetivo:** Comprobar que se pueda registrar una persona protegida con un identificador único.
- **Datos de prueba:** Identificador TEST-001, nombre Laura, apellido Prueba.
- **Procedimiento:** Ingresar los datos y solicitar el registro.
- **Resultado esperado:** El sistema guarda correctamente la persona.
- **Estado:** Pendiente de ejecución.

### CP-02. Identificador duplicado

- **Objetivo:** Comprobar que no se permita registrar dos personas con el mismo identificador.
- **Datos de prueba:** Identificador TEST-001, previamente registrado.
- **Procedimiento:** Intentar registrar otra persona con ese identificador.
- **Resultado esperado:** El sistema rechaza el registro e informa del identificador duplicado.
- **Estado:** Pendiente de ejecución.

### CP-03. Información incompleta

- **Objetivo:** Comprobar que el sistema detecte la falta de datos obligatorios.
- **Datos de prueba:** Registro sin uno o varios datos obligatorios.
- **Procedimiento:** Intentar guardar el registro incompleto
