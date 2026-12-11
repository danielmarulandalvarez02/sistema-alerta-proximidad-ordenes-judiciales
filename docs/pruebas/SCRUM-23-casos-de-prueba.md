\# Casos de prueba – SCRUM-23: Visualizar ubicaciones simuladas en un mapa



\*\*Historia:\*\* SCRUM-23 – Visualizar ubicaciones simuladas en un mapa  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita visualizar ubicaciones simuladas mediante marcadores en un mapa, representar las zonas de protección correspondientes, informar cuando el mapa no pueda cargarse y mostrar las ubicaciones de acuerdo con los datos geográficos registrados.



\## Consideraciones



\- Todas las pruebas deben utilizar ubicaciones, personas y zonas de protección ficticias.

\- No se deben utilizar datos personales ni ubicaciones reales.

\- Deben existir ubicaciones simuladas y zonas de protección válidas para las pruebas de visualización.

\- Los casos se diseñaron a partir de los criterios de aceptación de SCRUM-23.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Visualización de ubicaciones y zonas de protección en el mapa



\*\*Criterio relacionado:\*\* 1.



\*\*Precondiciones:\*\*

\- Existen ubicaciones simuladas registradas correctamente.

\- Existen zonas de protección válidas.

\- El usuario tiene autorización para consultar el mapa.



\*\*Datos de prueba:\*\*

\- Ubicaciones ficticias previamente registradas.

\- Zonas de protección ficticias válidas.

\- Coordenadas geográficas asociadas a cada registro.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la funcionalidad de visualización del mapa.

3\. Esperar a que el mapa cargue.

4\. Verificar que las ubicaciones registradas aparezcan mediante marcadores.

5\. Verificar que se representen las zonas de protección correspondientes.



\*\*Resultado esperado:\*\*

\- El mapa se carga correctamente.

\- Las ubicaciones simuladas se muestran mediante marcadores.

\- Las zonas de protección válidas se representan en el mapa.

\- La información visualizada corresponde a los registros disponibles.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Información cuando el mapa no puede cargarse



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para acceder a la visualización del mapa.

\- Se presenta una condición controlada que impide cargar el mapa.



\*\*Datos de prueba:\*\*

\- Acceso a la funcionalidad del mapa.

\- Simulación de un fallo de carga del mapa.



\*\*Pasos:\*\*

1\. Ingresar al sistema.

2\. Acceder a la funcionalidad de visualización del mapa.

3\. Provocar o simular una condición en la que el mapa no pueda cargarse.

4\. Observar la respuesta de la interfaz.



\*\*Resultado esperado:\*\*

\- La interfaz identifica que el mapa no pudo cargarse.

\- El sistema informa al usuario sobre el problema.

\- La interfaz no presenta el mapa como si hubiera cargado correctamente.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Correspondencia entre la ubicación visualizada y los datos geográficos registrados



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existe una ubicación simulada registrada correctamente.

\- La ubicación contiene coordenadas geográficas válidas.

\- El usuario puede consultar el mapa y la información de la ubicación.



\*\*Datos de prueba:\*\*

\- Ubicación ficticia previamente registrada.

\- Coordenadas geográficas almacenadas para dicha ubicación.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la visualización del mapa.

3\. Identificar el marcador correspondiente a la ubicación registrada.

4\. Consultar la representación o información del marcador.

5\. Comparar la posición mostrada con las coordenadas geográficas almacenadas.



\*\*Resultado esperado:\*\*

\- El marcador corresponde a la ubicación registrada.

\- La representación geográfica coincide con las coordenadas almacenadas.

\- No se presentan diferencias entre los datos registrados y la ubicación mostrada en el mapa.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron tres casos de prueba para verificar los tres criterios de aceptación de SCRUM-23.



La ejecución funcional y la verificación de correspondencia geográfica quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar la visualización de ubicaciones mediante marcadores, la representación de zonas de protección, el manejo de errores de carga y la correspondencia entre las coordenadas registradas y su representación en el mapa.

