\# Casos de prueba – SCRUM-18: Gestionar el estado de las órdenes simuladas



\*\*Historia:\*\* SCRUM-18 – Gestionar el estado de las órdenes simuladas  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita actualizar correctamente el estado de las órdenes simuladas, consultar el estado registrado y evitar la generación de nuevas alertas para órdenes suspendidas, vencidas o finalizadas bajo las reglas ordinarias del prototipo.



\## Consideraciones



\- Todas las pruebas deben utilizar órdenes, usuarios y datos ficticios.

\- No se deben utilizar datos de personas reales ni ubicaciones reales.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-18.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Actualización válida del estado de una orden



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- Existe una orden simulada previamente registrada.

\- El usuario tiene autorización para modificar el estado de las órdenes.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-018.

\- Estado actual de la orden.

\- Nuevo estado permitido por el sistema.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Buscar y seleccionar una orden simulada existente.

3\. Seleccionar un nuevo estado permitido.

4\. Confirmar la operación.



\*\*Resultado esperado:\*\*

\- El sistema acepta la operación válida.

\- El estado de la orden se actualiza correctamente.

\- La información queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Consulta del estado actualizado de una orden



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- Existe una orden simulada cuyo estado fue actualizado correctamente.

\- El usuario tiene autorización para consultar la orden.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-018.

\- Nuevo estado registrado durante la prueba CP-01.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Buscar la orden simulada.

3\. Consultar su información.

4\. Verificar el estado que muestra el sistema.



\*\*Resultado esperado:\*\*

\- El sistema permite consultar la orden.

\- Se visualiza el estado actualizado y registrado.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. No generación de nuevas alertas para órdenes suspendidas, vencidas o finalizadas



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existen órdenes simuladas ficticias en los estados suspendida, vencida y finalizada.

\- El prototipo dispone de la evaluación de proximidad y generación de alertas.

\- Se pueden utilizar ubicaciones simuladas que activen normalmente una condición de proximidad.



\*\*Datos de prueba:\*\*

\- Orden ficticia ORD-TEST-018-A: suspendida.

\- Orden ficticia ORD-TEST-018-B: vencida.

\- Orden ficticia ORD-TEST-018-C: finalizada.

\- Ubicaciones ficticias que permitan evaluar la proximidad.



\*\*Pasos:\*\*



\*\*Escenario A: Orden suspendida\*\*

1\. Seleccionar una orden simulada en estado suspendida.

2\. Simular una condición de proximidad que normalmente generaría una alerta.

3\. Verificar si se genera una nueva alerta para esa orden.



\*\*Escenario B: Orden vencida\*\*

1\. Seleccionar una orden simulada en estado vencida.

2\. Simular una condición de proximidad que normalmente generaría una alerta.

3\. Verificar si se genera una nueva alerta para esa orden.



\*\*Escenario C: Orden finalizada\*\*

1\. Seleccionar una orden simulada en estado finalizada.

2\. Simular una condición de proximidad que normalmente generaría una alerta.

3\. Verificar si se genera una nueva alerta para esa orden.



\*\*Resultado esperado:\*\*

\- Para la orden suspendida no se generan nuevas alertas bajo las reglas ordinarias.

\- Para la orden vencida no se generan nuevas alertas bajo las reglas ordinarias.

\- Para la orden finalizada no se generan nuevas alertas bajo las reglas ordinarias.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron tres casos de prueba para verificar los tres criterios de aceptación de SCRUM-18.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar la actualización y consulta de los estados de las órdenes simuladas, así como la restricción de nuevas alertas para órdenes suspendidas, vencidas o finalizadas.

