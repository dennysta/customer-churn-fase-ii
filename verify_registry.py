
import hashlib
import json
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent
REGISTRY_FILE = BASE_DIR / "model_registry" / "manifest.json"
MODELS_DIR = BASE_DIR / "modelos"


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def verify_registry():
    with open(REGISTRY_FILE, "r", encoding="utf-8") as file:
        manifest = json.load(file)

    results = []

    for model_name, info in manifest["models"].items():
        model_path = MODELS_DIR / info["file"]

        if not model_path.exists():
            results.append(f"{model_name}: ERROR - Archivo no encontrado")
            continue

        current_hash = calculate_sha256(model_path)
        expected_hash = info["sha256"]

        if current_hash == expected_hash:
            results.append(f"{model_name}: OK - Hash válido")
        else:
            results.append(
                f"{model_name}: ERROR - Hash no coincide\n"
                f"  Esperado: {expected_hash}\n"
                f"  Actual:   {current_hash}"
            )

    return results


if __name__ == "__main__":
    print("VERIFICACIÓN DE INTEGRIDAD DEL REGISTRO")
    print("=" * 45)

    results = verify_registry()

    for result in results:
        print(result)

    if all("OK" in result for result in results):
        print("\nTodos los modelos son íntegros.")
        sys.exit(0)
    else:
        print("\nSe detectaron problemas de integridad.")
        sys.exit(1)
