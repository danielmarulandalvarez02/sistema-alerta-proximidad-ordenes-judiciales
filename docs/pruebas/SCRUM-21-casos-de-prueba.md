\# Casos de prueba – SCRUM-21: Configurar distancias de alerta



\*\*Historia:\*\* SCRUM-21 – Configurar distancias de alerta  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita configurar y almacenar distancias de alerta válidas, rechace valores incorrectos y permita consultar posteriormente la distancia configurada para una zona de protección.



\## Consideraciones



\- Todas las pruebas deben utilizar zonas de protección y datos ficticios.

\- Los valores de distancia deben respetar el rango permitido definido por el sistema.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-21.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Configuración y almacenamiento de una distancia de alerta válida



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para configurar distancias de alerta.

\- Existe una zona de protección registrada.

\- Se conoce el rango de distancia permitido por el sistema.



\*\*Datos de prueba:\*\*

\- Zona ficticia: ZONA-TEST-021.

\- Distancia numérica positiva dentro del rango permitido.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la configuración de distancias de alerta.

3\. Seleccionar la zona de protección correspondiente.

4\. Ingresar una distancia válida dentro del rango permitido.

5\. Guardar la configuración.



\*\*Resultado esperado:\*\*

\- El sistema acepta la distancia ingresada.

\- La configuración se guarda correctamente.

\- La distancia queda asociada a la zona de protección seleccionada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Rechazo de distancias negativas, no numéricas o fuera del rango permitido



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para configurar distancias de alerta.

\- Existe una zona de protección registrada.



\*\*Datos de prueba:\*\*

\- Una distancia negativa.

\- Un valor no numérico.

\- Una distancia inferior o superior a los límites permitidos.



\*\*Pasos:\*\*



\*\*Escenario A: Distancia negativa\*\*

1\. Acceder a la configuración de distancias de alerta.

2\. Seleccionar una zona de protección.

3\. Ingresar una distancia negativa.

4\. Intentar guardar la configuración.



\*\*Escenario B: Valor no numérico\*\*

1\. Ingresar un texto o caracteres no numéricos en el campo de distancia.

2\. Intentar guardar la configuración.



\*\*Escenario C: Distancia fuera del rango\*\*

1\. Ingresar una distancia inferior o superior al rango permitido.

2\. Intentar guardar la configuración.



\*\*Resultado esperado:\*\*

\- El sistema rechaza los valores negativos.

\- El sistema rechaza los valores no numéricos.

\- El sistema rechaza las distancias que estén fuera del rango permitido.

\- Ninguno de los valores inválidos queda almacenado.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Consulta de la distancia de alerta configurada



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existe una zona de protección con una distancia de alerta guardada correctamente.

\- El usuario tiene autorización para consultar la configuración.



\*\*Datos de prueba:\*\*

\- Zona ficticia: ZONA-TEST-021.

\- Distancia válida previamente almacenada.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la consulta de configuración de zonas de protección.

3\. Buscar la zona de protección registrada.

4\. Consultar su configuración.

5\. Verificar la distancia de alerta mostrada.



\*\*Resultado esperado:\*\*

\- El sistema permite consultar la configuración de la zona.

\- Se muestra la distancia de alerta registrada.

\- El valor consultado coincide con el valor que se guardó previamente.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron tres casos de prueba para verificar los tres criterios de aceptación de SCRUM-21.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar el almacenamiento de distancias de alerta válidas, el rechazo de valores incorrectos y la consulta posterior de la distancia configurada.

