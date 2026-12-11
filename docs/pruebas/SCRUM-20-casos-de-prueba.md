\# Casos de prueba – SCRUM-20: Registrar zonas de protección simuladas



\*\*Historia:\*\* SCRUM-20 – Registrar zonas de protección simuladas  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita registrar zonas de protección simuladas asociadas a órdenes, valide las coordenadas geográficas ingresadas y permita consultar posteriormente la información registrada.



\## Consideraciones



\- Todas las pruebas deben utilizar órdenes, usuarios, coordenadas y ubicaciones ficticias.

\- No se deben utilizar ubicaciones reales ni datos de personas reales.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-20.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Registro correcto de una zona de protección simulada



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar zonas de protección.

\- Existe una orden simulada previamente registrada.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-020.

\- Coordenadas ficticias válidas dentro de los rangos geográficos permitidos.

\- Información de la zona requerida por el sistema.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de zonas de protección.

3\. Seleccionar una orden simulada existente.

4\. Ingresar las coordenadas ficticias válidas.

5\. Completar la información obligatoria.

6\. Guardar la zona de protección.



\*\*Resultado esperado:\*\*

\- El sistema acepta el registro.

\- La zona de protección queda guardada correctamente.

\- La zona queda asociada a la orden seleccionada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Registro con coordenadas incompletas o fuera de rangos geográficos válidos



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar zonas de protección.

\- Existe una orden simulada previamente registrada.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-020.

\- Coordenadas incompletas para el primer escenario.

\- Coordenadas fuera de los rangos geográficos válidos para el segundo escenario.



\*\*Pasos:\*\*



\*\*Escenario A: Coordenadas incompletas\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de zonas de protección.

3\. Seleccionar una orden simulada.

4\. Ingresar coordenadas incompletas.

5\. Intentar guardar la zona.



\*\*Escenario B: Coordenadas fuera de rango\*\*

1\. Acceder nuevamente al registro de zonas de protección.

2\. Seleccionar una orden simulada.

3\. Ingresar coordenadas que estén fuera de los rangos geográficos válidos.

4\. Intentar guardar la zona.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro cuando las coordenadas están incompletas.

\- El sistema rechaza el registro cuando las coordenadas están fuera de los rangos geográficos válidos.

\- La zona no queda registrada en ninguno de los dos escenarios.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Consulta de una zona de protección registrada



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existe una zona de protección simulada registrada correctamente.

\- La zona está asociada a una orden simulada.

\- El usuario tiene autorización para consultar la información.



\*\*Datos de prueba:\*\*

\- Orden ficticia: ORD-TEST-020.

\- Coordenadas ficticias utilizadas durante el registro de la zona.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la consulta de zonas de protección.

3\. Buscar la zona registrada.

4\. Consultar su información.

5\. Verificar las coordenadas y la orden asociada.



\*\*Resultado esperado:\*\*

\- El sistema permite consultar la zona registrada.

\- Se visualizan las coordenadas de la zona.

\- Se identifica correctamente la orden simulada asociada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron tres casos de prueba para verificar los tres criterios de aceptación de SCRUM-20.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar el registro de zonas de protección simuladas, la validación de coordenadas geográficas y la consulta de la información y su asociación con una orden.

