# Guía paso a paso para ejecutar el proyecto en tu computador

Esta guía asume Windows 10/11. Al final hay notas para macOS / Linux.

---

## Paso 0. Instalar lo necesario (solo una vez)

| Programa | Para qué | Dónde |
|---|---|---|
| **Python 3.10 o superior** | Backend, servidor del frontend y scripts | https://www.python.org/downloads/ – en el instalador marca **"Add python.exe to PATH"** |
| **Git** | Descargar y subir cambios | https://git-scm.com/download/win |
| **Visual Studio Code** (opcional) | Editar el código | https://code.visualstudio.com/ |
| Navegador Chrome, Edge o Firefox | Usar el frontend | — |

Comprueba en una terminal (PowerShell o CMD):

```
python --version
git --version
```

Si `python` no se reconoce, prueba con `py --version` y usa `py` en lugar de `python` en todos los comandos.

---

## Paso 1. Descargar el proyecto actualizado

Si no lo tienes:

```
git clone https://github.com/danielmarulandalvarez02/sistema-alerta-proximidad-ordenes-judiciales.git
cd sistema-alerta-proximidad-ordenes-judiciales
```

Si ya lo tienes:

```
cd sistema-alerta-proximidad-ordenes-judiciales
git checkout main
git pull origin main
```

Comprueba que tienes el commit del backend: `git log --oneline -1` debe mostrar `d5c157c` (o uno posterior).

## Paso 2. Crear tu rama de trabajo

```
git checkout -b feature/frontend-integrante-3
```

## Paso 3. Copiar los archivos de la entrega

Descomprime el .zip y copia su contenido **en la raíz del repositorio** (donde están `backend/`, `docs/` y `README.md`).
Deben quedar así:

```
sistema-alerta-proximidad-ordenes-judiciales/
├── backend/            (ya existía, no se toca)
├── frontend/           (nuevo)
├── scripts/            (nuevo)
├── docs/
│   ├── frontend-integrante-3.md   (nuevo)
│   ├── guia-ejecucion-local.md    (nuevo)
│   └── evidencias/                (nuevo)
└── tests/              (ya existía, no se toca)
```

## Paso 4. Preparar el backend (solo la primera vez)

Recomendado: usar un entorno virtual.

```
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

Si PowerShell bloquea `activate`, ejecuta una vez:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a intentar (o usa CMD).

## Paso 5. Encender el backend – Terminal 1

```
cd backend
venv\Scripts\activate
python run.py
```

Déjala abierta. Comprueba en el navegador: <http://127.0.0.1:5000/api/estado>
Debe mostrar `{"api": "activa", "base_de_datos": "conectada"}`.

## Paso 6. Encender el frontend – Terminal 2

Abre **otra** terminal en la raíz del proyecto:

```
cd frontend
python -m http.server 8080
```

Abre <http://localhost:8080>. Abajo a la izquierda debe aparecer un punto verde con "API activa · BD conectada".

## Paso 7. Cargar datos ficticios de demostración – Terminal 3 (opcional)

Desde la raíz del proyecto, con el backend encendido:

```
python scripts/cargar_datos_prueba.py
```

Crea 2 personas protegidas, 2 restringidas, 2 órdenes, 3 zonas con distancia y 4 ubicaciones alrededor del punto de ejemplo (5.0689, -75.5174).
Puedes ejecutarlo varias veces sin duplicar registros. Luego entra a **Mapa** en el frontend.

## Paso 8. Ejecutar las pruebas de integración

```
python scripts/pruebas_integracion.py
```

Debe terminar con `13/13 pruebas aprobadas` y crear un reporte en `docs/evidencias/`.
Después realiza las pruebas manuales de la tabla 8.2 de `docs/frontend-integrante-3.md` y guarda capturas en `docs/evidencias/`.

## Paso 9. Subir los cambios a GitHub

```
git status
git add frontend scripts docs/frontend-integrante-3.md docs/guia-ejecucion-local.md docs/evidencias
git commit -m "Agrega frontend, integración con la API y pruebas de integración (Integrante 3)"
git push -u origin feature/frontend-integrante-3
```

No agregues `backend/instance/alertas.db` ni la carpeta `venv` (ya están en `.gitignore`).

Luego en GitHub abre un **Pull Request** de `feature/frontend-integrante-3` hacia `main` y pide revisión al equipo antes de fusionar.
Si `main` cambió mientras trabajabas:

```
git checkout main
git pull origin main
git checkout feature/frontend-integrante-3
git merge main
```

Resuelve conflictos si aparecen (sin borrar el trabajo de otros) y vuelve a hacer `git push`.

---

## Pruebas entre dos computadores (pruebas conjuntas)

1. En el computador del **backend**, averigua su IP con `ipconfig` (campo "Dirección IPv4", por ejemplo `192.168.1.20`).
   El backend ya escucha en todas las interfaces (`host="0.0.0.0"`).
2. Permite el puerto 5000 en el Firewall de Windows de ese computador (cuando Windows pregunte, marca "Redes privadas" y Permitir).
3. Ambos computadores deben estar en la **misma red**.
4. En el computador del **frontend**, ve a **Inicio → Conexión con el backend**, escribe
   `http://192.168.1.20:5000/api` y pulsa **Guardar y probar**.
5. Para las pruebas automáticas desde el otro computador (PowerShell):
   `$env:API_BASE_URL="http://192.168.1.20:5000/api"; python scripts/pruebas_integracion.py`

Nunca uses `127.0.0.1` para conectar dos computadores distintos.

---

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `python` no se reconoce | Usa `py`, o reinstala Python marcando "Add to PATH" |
| `No module named flask` | Activa el entorno virtual y ejecuta `python -m pip install -r requirements.txt` dentro de `backend` |
| "API sin conexión" en el frontend | Verifica que la Terminal 1 siga abierta con `python run.py` y la dirección en Inicio |
| Puerto 5000 u 8080 ocupado | Cierra el otro programa o usa otro puerto para el frontend: `python -m http.server 8081` |
| El mapa sale gris sin calles | Falta Internet para el mapa base; los marcadores igual se muestran |
| El mapa no aparece y sale "No se pudo cargar la librería del mapa" | Sin Internet para Leaflet; conecta y recarga (Ctrl + F5) |
| Error 409 al registrar | La identificación o el código de orden ya existe: usa otro valor |
| Quiero empezar con la base de datos vacía | Apaga el backend y borra `backend/instance/alertas.db`; se recrea al iniciar |
| Cambios del frontend no se ven | Recarga con Ctrl + F5 |

## macOS / Linux

Usa `python3` en lugar de `python`, y para activar el entorno virtual: `source venv/bin/activate`.
Para la IP usa `ifconfig` o `ip addr`.
