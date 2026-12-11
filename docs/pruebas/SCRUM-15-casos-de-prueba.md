# SCRUM-15 — Casos de prueba

**Historia:** Consultar órdenes de alejamiento.  
**Responsable de pruebas:** Integrante 1.  
**Estado general:** Pendiente de ejecución.

## CP-01. Consulta de órdenes con filtros válidos

- **Objetivo:** Verificar que el sistema muestre las órdenes simuladas que coincidan con los filtros utilizados.
- **Precondición:** Existen órdenes simuladas registradas y el usuario está autorizado.
- **Procedimiento:**
  1. Ingresar como usuario autorizado.
  2. Acceder a la consulta de órdenes de alejamiento.
  3. Introducir filtros válidos.
  4. Ejecutar la búsqueda.
  5. Revisar los resultados obtenidos.
- **Resultado esperado:** El sistema muestra las órdenes que coinciden con los criterios de búsqueda.
- **Estado:** Pendiente de ejecución.

## CP-02. Consulta sin resultados

- **Objetivo:** Verificar que el sistema informe cuando una búsqueda no encuentra coincidencias.
- **Precondición:** El usuario está autorizado para consultar órdenes.
- **Procedimiento:**
  1. Acceder a la consulta de órdenes.
  2. Introducir filtros válidos que no coincidan con ninguna orden registrada.
  3. Ejecutar la búsqueda.
- **Resultado esperado:** El sistema informa que no se encontraron resultados.
- **Estado:** Pendiente de ejecución.

## CP-03. Restricción de acceso por falta de permisos

- **Objetivo:** Verificar que un usuario sin los permisos correspondientes no pueda consultar información restringida.
- **Precondición:** Existe información protegida por permisos y un usuario que no tiene autorización para consultarla.
- **Procedimiento:**
  1. Ingresar con un usuario que no tenga los permisos necesarios.
  2. Intentar acceder a la información restringida.
  3. Verificar la respuesta del sistema.
- **Resultado esperado:** El sistema impide el acceso a la información según los permisos establecidos.
- **Estado:** Pendiente de ejecución.

**Nota:** Las pruebas deben realizarse con órdenes, usuarios e información ficticios. La ejecución funcional queda pendiente hasta disponer de la implementación.
