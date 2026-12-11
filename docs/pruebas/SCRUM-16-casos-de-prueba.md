\# Casos de prueba – SCRUM-16: Crear órdenes de alejamiento simuladas



\*\*Historia:\*\* SCRUM-16 – Crear órdenes de alejamiento simuladas  

\*\*Responsable:\*\* Integrante 1  

\*\*Estado general:\*\* Pendiente de ejecución



\## Objetivo



Verificar que el sistema permita crear y guardar correctamente órdenes de alejamiento simuladas, valide la información obligatoria, rechace identificadores duplicados y fechas inconsistentes, permita asociar personas ficticias y deje las órdenes disponibles para su consulta.



\## Consideraciones



\- Todas las pruebas deben utilizar órdenes, usuarios, personas y datos ficticios.

\- No se deben utilizar datos de personas reales ni ubicaciones reales.

\- Los casos están diseñados a partir de los criterios de aceptación de SCRUM-16.

\- La ejecución funcional queda pendiente hasta disponer de la implementación.



\---



\## CP-01. Registro correcto de una orden simulada



\*\*Criterio relacionado:\*\* 1 y 5.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar órdenes.

\- Existen una persona protegida ficticia y una persona sujeta a restricciones ficticia, registradas y habilitadas para asociarse.



\*\*Datos de prueba:\*\*

\- Identificador único ficticio: ORD-TEST-001.

\- Información obligatoria válida según los campos definidos por el sistema.

\- Fechas consistentes.

\- Una persona protegida ficticia.

\- Una persona sujeta a restricciones ficticia.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar la información obligatoria válida.

4\. Asociar una persona protegida y una persona sujeta a restricciones.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema acepta el registro.

\- La orden queda guardada correctamente.

\- Las dos personas quedan asociadas a la orden.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-02. Registro con campos obligatorios incompletos



\*\*Criterio relacionado:\*\* 2.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar órdenes.



\*\*Datos de prueba:\*\*

\- Información de una orden ficticia con uno o más campos obligatorios incompletos.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Dejar incompleto uno o más campos obligatorios.

4\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa cuáles son los datos obligatorios que faltan.

\- La orden no queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-03. Registro con identificador duplicado



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- Existe una orden simulada previamente registrada con el identificador de prueba.

\- El usuario tiene autorización para registrar órdenes.



\*\*Datos de prueba:\*\*

\- Identificador ficticio ya utilizado: ORD-TEST-001.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar un identificador que ya pertenece a otra orden.

4\. Completar los demás datos con información ficticia válida.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa que el identificador ya está en uso.

\- No crea una segunda orden con el mismo identificador.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-04. Registro con fechas inconsistentes



\*\*Criterio relacionado:\*\* 3.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para registrar órdenes.



\*\*Datos de prueba:\*\*

\- Orden ficticia con fechas que incumplen las reglas de consistencia establecidas por el sistema.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar la información obligatoria.

4\. Introducir fechas inconsistentes.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa que existe un problema con las fechas.

\- La orden no queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-05. Consulta de una orden registrada correctamente



\*\*Criterio relacionado:\*\* 4.



\*\*Precondiciones:\*\*

\- Existe una orden simulada registrada correctamente.

\- El usuario tiene autorización para consultarla.



\*\*Datos de prueba:\*\*

\- Identificador ficticio de la orden: ORD-TEST-001.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder a la consulta de órdenes.

3\. Buscar la orden registrada mediante un criterio de consulta disponible.

4\. Revisar el resultado.



\*\*Resultado esperado:\*\*

\- El sistema encuentra la orden registrada.

\- La información de la orden está disponible para su consulta.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-06. Asociación de una persona protegida inexistente



\*\*Criterio relacionado:\*\* 6.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para crear órdenes.

\- Existe una persona sujeta a restricciones ficticia y válida.

\- La persona protegida utilizada en la prueba no está registrada.



\*\*Datos de prueba:\*\*

\- Identificador ficticio de persona protegida inexistente.

\- Persona sujeta a restricciones ficticia previamente registrada.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar la información obligatoria.

4\. Intentar asociar una persona protegida que no existe.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa que la persona protegida no existe o no puede asociarse.

\- La orden no queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-07. Asociación de una persona sujeta a restricciones inexistente



\*\*Criterio relacionado:\*\* 6.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para crear órdenes.

\- Existe una persona protegida ficticia y válida.

\- La persona sujeta a restricciones utilizada en la prueba no está registrada.



\*\*Datos de prueba:\*\*

\- Persona protegida ficticia previamente registrada.

\- Identificador ficticio de persona sujeta a restricciones inexistente.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar la información obligatoria.

4\. Intentar asociar una persona sujeta a restricciones que no existe.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa que la persona sujeta a restricciones no existe o no puede asociarse.

\- La orden no queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## CP-08. Asociación de una persona que no cumple las condiciones



\*\*Criterio relacionado:\*\* 6.



\*\*Precondiciones:\*\*

\- El usuario tiene autorización para crear órdenes.

\- Existen personas ficticias registradas.

\- Una de las personas seleccionadas no cumple las condiciones definidas por el sistema para asociarse a la orden.



\*\*Datos de prueba:\*\*

\- Orden con información ficticia válida.

\- Una persona ficticia registrada que no cumple las condiciones de asociación.



\*\*Pasos:\*\*

1\. Ingresar al sistema con un usuario autorizado.

2\. Acceder al registro de órdenes simuladas.

3\. Ingresar la información obligatoria.

4\. Seleccionar una persona que no cumple las condiciones para asociarse.

5\. Intentar guardar la orden.



\*\*Resultado esperado:\*\*

\- El sistema rechaza el registro.

\- Informa el problema relacionado con la asociación.

\- La orden no queda registrada.



\*\*Estado:\*\* Pendiente de ejecución.



\---



\## Resultado general



Se diseñaron ocho casos de prueba para verificar los seis criterios de aceptación de SCRUM-16.



La ejecución funcional y la verificación de persistencia quedan pendientes hasta disponer de la implementación correspondiente.



\*\*Conclusión:\*\* Los casos permiten comprobar tanto el registro correcto de órdenes simuladas como el rechazo de registros inválidos y asociaciones incorrectas.

