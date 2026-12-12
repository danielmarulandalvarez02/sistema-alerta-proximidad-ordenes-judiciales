\# Seguimiento de pruebas - Integrante 1



\## 1. Objetivo



Registrar el avance del diseño, preparación y ejecución de las

pruebas asociadas a las historias de usuario del Sprint 1.



El objetivo es verificar que las funcionalidades cumplan sus

criterios de aceptación y que la información registrada pueda

consultarse correctamente.



\## 2. Estado de las historias



| Historia | Casos diseñados | Estado de ejecución |

|---|---:|---|

| SCRUM-13 | 4 | Pendiente de implementación real |

| SCRUM-14 | 5 | Pendiente de implementación real |

| SCRUM-15 | 3 | Pendiente de implementación real |

| SCRUM-16 | 8 | Pendiente de implementación real |

| SCRUM-17 | 4 | Pendiente de implementación real |

| SCRUM-18 | 3 | Pendiente de implementación real |

| SCRUM-20 | 3 | Pendiente de implementación real |

| SCRUM-21 | 3 | Pendiente de implementación real |

| SCRUM-22 | 4 | Pendiente de implementación real |

| SCRUM-23 | 3 | Pendiente de implementación real |



Total: 40 casos de prueba diseñados.



\## 3. Herramientas de apoyo desarrolladas



Se prepararon utilidades automatizadas para facilitar las

comprobaciones durante las pruebas:



\- `validaciones.py`: verifica códigos de respuesta HTTP,

&#x20; respuestas JSON y presencia de campos.

\- `persistencia.py`: compara los datos registrados con los

&#x20; datos recuperados en una consulta.

\- `coordenadas.py`: verifica los límites geográficos de

&#x20; latitud y longitud.



Cada herramienta cuenta con pruebas unitarias propias.



\## 4. Resultado de las pruebas automatizadas



Última ejecución registrada:



\- 26 pruebas aprobadas.

\- 1 prueba omitida.

\- 0 pruebas fallidas.



La prueba omitida corresponde a la configuración de la API,

que todavía no está disponible.



Las pruebas aprobadas verifican las herramientas de apoyo,

la configuración de pytest y los prototipos de prueba existentes

para SCRUM-13 y SCRUM-14.



Estos resultados no representan la validación funcional

del sistema completo ni la comprobación de persistencia

en una base de datos real.



\## 5. Actividades pendientes



\- Conectar las pruebas de integración con la API real.

\- Ejecutar los casos de prueba contra las funcionalidades

&#x20; implementadas.

\- Verificar que los datos permanezcan almacenados después

&#x20; de registrarlos y consultarlos nuevamente.

\- Documentar los resultados reales de cada caso.

\- Registrar evidencias y defectos encontrados.

\- Actualizar el estado de las subtareas correspondientes en Jira.



\## 6. Criterio para cerrar las pruebas



Una historia podrá considerarse verificada cuando sus casos

correspondientes se hayan ejecutado contra la implementación

real, se hayan comprobado los criterios de aceptación y exista

evidencia de los resultados.



La documentación o las pruebas auxiliares por sí solas no

son suficientes para marcar una historia como completada.

