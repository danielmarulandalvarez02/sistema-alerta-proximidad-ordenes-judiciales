\# Casos de prueba – SCRUM-22: Registrar ubicaciones simuladas



\*\*Historia:\*\* SCRUM-22 – Registrar ubicaciones simuladas  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita registrar ubicaciones simuladas asociadas a una persona, valide las coordenadas geográficas y los datos obligatorios, y permita consultar posteriormente la información almacenada.



\## Consideraciones



\- Todas las pruebas deben utilizar personas y ubicaciones ficticias.

\- No se deben utilizar datos personales ni ubicaciones reales.

\- Las coordenadas deben respetar los rangos geográficos válidos definidos por el sistema.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-22.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Registro correcto de una ubicación simulada



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar ubicaciones.

\- Existe una persona ficticia previamente registrada.



\*\*Datos de prueba:\*\*

\- Persona ficticia: PERSONA-TEST-022.

\- Coordenadas geográficas válidas.

\- Fecha y hora válidas.

\- Demás datos obligatorios solicitados por el sistema.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de ubicaciones simuladas.

3\. Seleccionar la persona ficticia correspondiente.

4\. Ingresar las coordenadas válidas.

5\. Registrar la fecha y hora.

6\. Completar los demás datos obligatorios.

7\. Guardar la ubicación.



\*\*Resultado esperado:\*\*

\- El sistema acepta el registro.

\- La ubicación queda almacenada correctamente.

\- La ubicación queda asociada a la persona seleccionada.

\- Se conservan las coordenadas y la fecha y hora registradas.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Rechazo de coordenadas fuera de los rangos geográficos válidos



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar ubicaciones.

\- Existe una persona ficticia previamente registrada.



\*\*Datos de prueba:\*\*

\- Persona ficticia: PERSONA-TEST-022.

\- Coordenadas fuera de los rangos geográficos válidos.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de ubicaciones simuladas.

3\. Seleccionar una persona ficticia.

4\. Ingresar coordenadas fuera de los rangos geográficos válidos.

5\. Completar los demás datos obligatorios.

6\. Intentar guardar la ubicación.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa que las coordenadas no son válidas.

\- La ubicación no queda almacenada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Rechazo de una ubicación con datos obligatorios incompletos



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar ubicaciones.

\- Existe una persona ficticia previamente registrada.



\*\*Datos de prueba:\*\*

\- Persona ficticia: PERSONA-TEST-022.

\- Registro con uno o más datos obligatorios faltantes, como coordenadas, fecha u hora.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de ubicaciones simuladas.

3\. Seleccionar una persona ficticia.

4\. Omitir uno o más datos obligatorios.

5\. Intentar guardar la ubicación.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa cuáles datos obligatorios están incompletos.

\- La ubicación no queda almacenada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-04. Consulta de la información de una ubicación registrada



\*\*Criterio relacionado:\*\* 4.



\*\*Precondiciones:\*\*

\- Existe una ubicación simulada registrada correctamente.

\- La ubicación está asociada a una persona ficticia.

\- El usuario tiene autorización para consultar la información.



\*\*Datos de prueba:\*\*

\- Persona ficticia: PERSONA-TEST-022.

\- Coordenadas utilizadas durante el registro.

\- Fecha y hora utilizadas durante el registro.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la consulta de ubicaciones simuladas.

3\. Buscar la ubicación previamente registrada.

4\. Consultar su información.

5\. Verificar las coordenadas.

6\. Verificar la persona asociada.

7\. Verificar la fecha y hora registradas.



\*\*Resultado esperado:\*\*

\- El sistema permite consultar la ubicación.

\- Se muestran las coordenadas registradas.

\- Se identifica correctamente la persona asociada.

\- Se muestran la fecha y hora correspondientes al registro.

\- La información coincide con los datos guardados inicialmente.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron cuatro casos de prueba para verificar los cuatro criterios de aceptación de SCRUM-22.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar el registro de ubicaciones simuladas, la validación de coordenadas y datos obligatorios, y la consulta posterior de la información almacenada.

