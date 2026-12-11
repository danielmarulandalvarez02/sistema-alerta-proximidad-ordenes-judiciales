# SCRUM-14 — Casos de prueba
**Historia:** Registrar personas sujetas a restricciones.  
**Responsable de pruebas:** Integrante 1.  
**Estado general:** Pendiente de ejecución.

## CP-01. Registro correcto de una persona sujeta a restricciones
- **Objetivo:** Verificar que el sistema guarde una persona con datos obligatorios válidos.
- **Precondición:** El usuario está autorizado.
- **Datos de prueba:** Identificador ficticio `TEST-RESTR-001` y demás datos obligatorios ficticios.
- **Procedimiento:**
  1. Ingresar como usuario autorizado.
  2. Abrir el registro de personas sujetas a restricciones.
  3. Completar los datos obligatorios con información ficticia válida.
  4. Guardar el registro.
- **Resultado esperado:** El sistema guarda correctamente la información.
- **Estado:** Pendiente de ejecución.

## CP-02. Validación de datos obligatorios
- **Objetivo:** Verificar que el sistema identifique los datos obligatorios que faltan.
- **Procedimiento:**
  1. Abrir el formulario de registro.
  2. Dejar vacío uno o varios datos obligatorios.
  3. Intentar guardar el registro.
- **Resultado esperado:** El sistema impide guardar el registro e indica qué información debe completarse.
- **Estado:** Pendiente de ejecución.

## CP-03. Consulta de una persona registrada
- **Objetivo:** Comprobar que una persona registrada pueda identificarse para asociarla a una orden simulada.
- **Precondición:** Existe una persona ficticia previamente registrada.
- **Procedimiento:**
  1. Consultar la persona mediante su identificador.
  2. Revisar la información que devuelve el sistema.
- **Resultado esperado:** El sistema permite localizar e identificar correctamente a la persona para asociarla a una orden simulada.
- **Estado:** Pendiente de ejecución.

## CP-04. Uso exclusivo de información ficticia
- **Objetivo:** Verificar que el registro y las simulaciones no utilicen información ni ubicaciones de personas reales.
- **Procedimiento:**
  1. Registrar una persona utilizando datos ficticios.
  2. Consultar su información.
  3. Revisar los datos utilizados en la simulación.
- **Resultado esperado:** El registro, la consulta y la simulación utilizan exclusivamente datos y ubicaciones ficticias.
- **Estado:** Pendiente de ejecución.

## CP-05. Rechazo de identificadores duplicados
- **Objetivo:** Verificar que no se registren dos personas con el mismo identificador.
- **Precondición:** Existe una persona registrada con el identificador `TEST-RESTR-001`.
- **Procedimiento:**
  1. Intentar registrar otra persona sujeta a restricciones.
  2. Introducir nuevamente el identificador `TEST-RESTR-001`.
  3. Intentar guardar el registro.
- **Resultado esperado:** El sistema rechaza el registro e informa que el identificador ya está en uso.
- **Estado:** Pendiente de ejecución.

**Nota:** Todos los datos empleados en estas pruebas deben ser ficticios. Ninguna prueba debe utilizar información personal ni ubicaciones de personas reales.
