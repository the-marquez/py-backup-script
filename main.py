
import os
import sys
import shutil
from typing import Final
from datetime import datetime

SOURCE_DIRECTORY: Final[str] = "C:\\Users\\x-user\\Desktop\\PySpace\\PyBackup\\MyFiles"
DESTINATION_DIRECTORY: Final[str] = "C:\\Users\\x-user\\Desktop\\PySpace\\PyBackup\\Backups"

def main(args: list | None)->None:
    date_now: str = datetime.now().strftime("%Y_%m_%d")
    new_dir: str = f"{date_now}_backup" 
    
    new_backup_path: str = os.path.join( DESTINATION_DIRECTORY, new_dir )  
    
    if not os.path.exists( new_backup_path ):
        os.makedirs( new_backup_path )
        print(f"Directorio para Backup creado en: {new_backup_path}")
    
    if not os.path.exists(SOURCE_DIRECTORY):
        raise FileNotFoundError(f"El directorio '{SOURCE_DIRECTORY}' no existe!")
    
    if len( os.listdir( SOURCE_DIRECTORY) ) == 0:
        print("Ho hay archivos para crear nueva copia de seguridad!")
        sys.exit(0)
    
    counter:int = 0
    
    for file in os.listdir(SOURCE_DIRECTORY):
        origin = os.path.join( SOURCE_DIRECTORY, file )
        destination = os.path.join( new_backup_path, file )
        shutil.move( origin, destination )
        counter = counter + 1
    
    print(f"Se han movido {counter} archivos hacia la ruta: {new_backup_path}...")
    
    print("Fin de Programa!")
    
    sys.exit(0)

if __name__ == "__main__":
    
    import sys
    
    main(sys.argv[1:])