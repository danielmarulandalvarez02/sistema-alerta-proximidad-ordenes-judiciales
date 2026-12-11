# Plan de pruebas
## Sistema de Alerta de Proximidad para Órdenes Judiciales de Alejamiento

### 1. Objetivo

Definir la estrategia para verificar que el prototipo cumpla con los requisitos funcionales y que la información registrada pueda almacenarse, consultarse y validarse correctamente.

### 2. Alcance

Las pruebas estarán enfocadas en las funcionalidades del Sprint 1:

- Registro de personas protegidas.
- Registro de personas sujetas a restricciones.
- Consulta de órdenes de alejamiento.
- Creación de órdenes de alejamiento simuladas.
- Actualización de órdenes de alejamiento simuladas.
- Gestión del estado de las órdenes.
- Registro de zonas de protección simuladas.
- Configuración de distancias de alerta.
- Registro de ubicaciones simuladas.
- Visualización de ubicaciones simuladas en un mapa.

### 3. Responsabilidades del Integrante 1

- Diseñar los casos de prueba a partir de las historias de usuario y sus criterios de aceptación.
- Verificar los resultados obtenidos durante las pruebas.
- Comprobar que los datos registrados puedan recuperarse posteriormente.
- Diseñar y preparar pruebas automatizadas.
- Documentar los resultados, errores y evidencias.
- Mantener actualizada la documentación de pruebas en GitHub.
- Registrar los avances correspondientes en Jira.

### 4. Tipos de pruebas

**Pruebas funcionales:** verifican que cada funcionalidad cumpla con los criterios de aceptación.

**Pruebas de validación:** comprueban que el sistema rechace datos incompletos, incorrectos o duplicados cuando corresponda.

**Pruebas de persistencia:** verifican que los datos registrados permanezcan almacenados y puedan consultarse posteriormente.

**Pruebas de integración:** comprueban que los componentes intercambien correctamente la información.

**Pruebas automatizadas:** permiten ejecutar verificaciones mediante código para reducir errores y repetir las pruebas de manera controlada.

### 5. Herramientas propuestas

- Python: lenguaje para desarrollar la automatización de pruebas.
- pytest: herramienta para organizar y ejecutar pruebas automatizadas.
- requests: biblioteca propuesta para realizar solicitudes HTTP cuando exista una API disponible.
- GitHub: almacenamiento del código y la documentación.
- Jira: seguimiento de las actividades y los resultados.

Estas herramientas corresponden a la estrategia de pruebas del Integrante 1. Su aplicación se ajustará a la tecnología y arquitectura que se definan para el prototipo.

### 6. Criterios para considerar una prueba aprobada

Una prueba se considerará aprobada cuando:

1. Se ejecute el procedimiento definido.
2. El resultado obtenido coincida con el resultado esperado.
3. No se presenten errores que incumplan el criterio de aceptación.
4. Cuando corresponda, se compruebe que la información guardada pueda recuperarse.

### 7. Registro de resultados

Cada prueba tendrá la siguiente información:

- Código de la prueba.
- Historia de usuario relacionada.
- Objetivo.
- Datos utilizados.
- Procedimiento.
- Resultado esperado.
- Resultado obtenido.
- Estado: pendiente, aprobada o fallida.
- Evidencia, cuando corresponda.

### 8. Estado actual

El plan de pruebas se encuentra documentado. La ejecución de las pruebas funcionales, de persistencia e integración queda pendiente hasta disponer de las funcionalidades correspondientes.

La estructura de automatización se preparará de acuerdo con las características técnicas que se definan para el prototipo.
