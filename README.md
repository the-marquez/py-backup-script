# PyBackup

Script en Python para organizar y mover archivos locales hacia carpetas de respaldo fechadas automáticamente con el formato `YYYY_MM_DD_backup`.

## Características

- **Organización diaria automática:** Crea un subdirectorio con la fecha actual (`YYYY_MM_DD_backup`) dentro de la ruta de destino si aún no existe.
- **Validación previa:** Verifica que el directorio de origen exista y contenga elementos antes de ejecutar el respaldo.
- **Sin dependencias externas:** Construido únicamente con la librería estándar de Python (`os`, `shutil`, `datetime`, `typing`).
- **Resumen en consola:** Muestra la ruta de destino generada y el total de elementos movidos al finalizar.

> **Nota sobre el comportamiento:** El script utiliza `shutil.move()`, por lo que **mueve** los archivos desde la carpeta de origen hacia el respaldo (dejando la carpeta de origen vacía). Si ejecutas el script más de una vez el mismo día con archivos del mismo nombre, se sobrescribirán en la carpeta de esa fecha.

## Requisitos

- Python **3.10** o superior.

## Estructura del proyecto

```text
py-backup-script/
├── MyFiles/          # Carpeta de origen (ignorada en Git)
├── Backups/          # Carpeta donde se generan los respaldos diarios (ignorada en Git)
├── main.py           # Script principal
├── .gitignore
└── README.md
```

## Instalación y uso

1. Clona el repositorio:
   ```bash
   git clone [https://github.com/the-marquez/py-backup-script.git](https://github.com/the-marquez/py-backup-script.git)
   cd py-backup-script
   ```

2. Configura las rutas de origen y destino en `main.py`:
   ```python
   SOURCE_DIRECTORY: Final[str] = r"C:\ruta\a\tu\carpeta\MyFiles"
   DESTINATION_DIRECTORY: Final[str] = r"C:\ruta\a\tu\carpeta\Backups"
   ```

3. Ejecuta el script:
   ```bash
   python main.py
   ```

## Ejemplo de salida

```text
Directorio para Backup creado en: C:\Users\x-user\Desktop\PySpace\PyBackup\Backups\2026_12_26_backup
Se han movido 5 elementos hacia la ruta: C:\Users\x-user\Desktop\PySpace\PyBackup\Backups\2026_12_26_backup
Fin de Programa!
```

## Licencia

Uso libre para fines educativos y personales.
