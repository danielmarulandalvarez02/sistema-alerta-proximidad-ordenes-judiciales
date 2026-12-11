\# Casos de prueba – SCRUM-17: Actualizar órdenes de alejamiento simuladas



\*\*Historia:\*\* SCRUM-17 – Actualizar órdenes de alejamiento simuladas  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita actualizar correctamente las órdenes de alejamiento simuladas, consultar los cambios realizados, rechazar modificaciones no autorizadas o con información inválida y conservar un registro de los cambios relevantes.



\## Consideraciones



\- Todas las pruebas deben utilizar órdenes, usuarios y datos ficticios.

\- No se deben utilizar datos de personas reales ni ubicaciones reales.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-17.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Actualización válida de una orden simulada



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- Existe una orden simulada previamente registrada.

\- El usuario tiene autorización para modificar órdenes.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-017.

\- Información nueva válida para modificar uno o varios datos de la orden.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Buscar y seleccionar una orden simulada existente.

3\. Modificar la información permitida de la orden.

4\. Guardar los cambios.



\*\*Resultado esperado:\*\*

\- El sistema acepta la modificación.

\- Los cambios se guardan correctamente.

\- La orden conserva su identificación y presenta la información modificada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Consulta de una orden después de actualizarla



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- Existe una orden simulada que fue modificada correctamente.

\- El usuario tiene autorización para consultar la orden.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-017.

\- Datos actualizados durante la prueba CP-01.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Buscar la orden simulada que fue modificada.

3\. Consultar su información.

4\. Comparar los datos visualizados con los cambios realizados.



\*\*Resultado esperado:\*\*

\- El sistema muestra la información actualizada.

\- Los cambios guardados permanecen disponibles después de la modificación.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Rechazo de modificación no autorizada o con datos inválidos



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existe una orden simulada previamente registrada.

\- Se dispone de un usuario sin autorización para modificar órdenes.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-017.

\- Usuario ficticio sin permisos de modificación.

\- Datos de modificación inválidos para un segundo escenario.



\*\*Pasos:\*\*



\*\*Escenario A: Usuario no autorizado\*\*

1\. Ingresar al sistema con un usuario sin autorización para modificar órdenes.

2\. Seleccionar una orden simulada.

3\. Intentar modificar su información.

4\. Intentar guardar los cambios.



\*\*Escenario B: Datos inválidos\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Seleccionar una orden simulada.

3\. Ingresar información inválida.

4\. Intentar guardar los cambios.



\*\*Resultado esperado:\*\*

\- El sistema rechaza la operación cuando el usuario no tiene autorización.

\- El sistema también rechaza la modificación cuando los datos son inválidos.

\- La información original de la orden no se modifica por las operaciones rechazadas.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-04. Conservación del registro de cambios relevantes



\*\*Criterio relacionado:\*\* 4.



\*\*Precondiciones:\*\*

\- Existe una orden simulada registrada.

\- El usuario tiene autorización para modificarla.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-017.

\- Datos originales y nuevos datos ficticios para realizar una modificación válida.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Seleccionar una orden simulada existente.

3\. Realizar una modificación válida.

4\. Guardar los cambios.

5\. Consultar el registro de cambios relevantes de la orden, si está disponible.



\*\*Resultado esperado:\*\*

\- La modificación se realiza correctamente.

\- El sistema conserva el registro de los cambios relevantes.

\- Es posible identificar la modificación realizada según la información que el sistema tenga definida para su registro.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron cuatro casos de prueba para verificar los cuatro criterios de aceptación de SCRUM-17.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar la actualización de órdenes simuladas, la persistencia de los cambios, las restricciones de autorización y la conservación del historial de modificaciones.

