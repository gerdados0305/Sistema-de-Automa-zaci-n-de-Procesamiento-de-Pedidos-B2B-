import os
import json
import shutil
from src.infrastructure.file_readers import CsvOrderReader, JsonOrderReader
from src.application.processors import OrderProcessor
from src.domain.exceptions import DomainError


# Configuración de carpetas
INPUT_DIR = 'input'
OUTPUT_DIR = 'output'
REJECTED_DIR = 'rejected'

READERS = {
    '.csv': CsvOrderReader(),
    '.json': JsonOrderReader()
}

def main():
    # Esto es para verificar que las capetas si existen xd
    for folder in [INPUT_DIR, OUTPUT_DIR, REJECTED_DIR]:
        os.makedirs(folder, exist_ok=True)

    processor = OrderProcessor()

    print(f"Iniciando procesamiento en {INPUT_DIR}...")

    for filename in os.listdir(INPUT_DIR):
        file_path = os.path.join(INPUT_DIR, filename)
        _, ext = os.path.splitext(filename)

        if ext.lower() not in READERS:
            continue 

        print(f"Procesando {filename}...")
        
        try:

            reader = READERS[ext.lower()]
            order = reader.read(file_path)
            result = processor.process(order)

            output_path = os.path.join(OUTPUT_DIR, f"{order.order_id}.json")
            with open(output_path, 'w') as f:
                json.dump(result, f, indent=4)
            
            print(f" -> Éxito. Guardado en {output_path}")

        except Exception as e:

            print(f" -> Error: {str(e)}")
            shutil.move(file_path, os.path.join(REJECTED_DIR, filename))
            error_file = os.path.join(REJECTED_DIR, f"{filename}_error.txt")
            with open(error_file, 'w') as f:
                f.write(f"Error procesando {filename}:\n{str(e)}")

if __name__ == "__main__":
    main()