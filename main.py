import subprocess
import os
import shlex

# ----------------------------
#  FUNCIONES DE UTILIDAD
# ----------------------------

def run(cmd, cwd):
    print(f"\n>> {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd)

def get_clipboard_path():
    try:
        output = subprocess.check_output(["xclip", "-selection", "clipboard", "-o"]).decode().strip()
        return output
    except:
        print("ERROR: No se pudo leer el portapapeles con xclip.")
        exit(1)

# ----------------------------
#  FLUJO PRINCIPAL
# ----------------------------

def main():
    print("=== Git Tool Python ===")

    base_dir = get_clipboard_path()
    print(f"\nCarpeta base detectada: {base_dir}")

    if not os.path.isdir(base_dir):
        print("ERROR: La ruta del portapapeles no es una carpeta.")
        exit(1)

    input("\nPresiona ENTER para iniciar 'git init'...")

    # 1. git init
    run("git init", cwd=base_dir)

    # 2. agregar remote
    remote = input("\nPega la URL de tu GitHub (sin .git): ").strip()
    run(f"git remote add origin {remote}.git", cwd=base_dir)

    # 3. crear rama
    rama = input("\nNombre de la rama a crear: ").strip()
    run(f"git checkout -b {rama}", cwd=base_dir)

    # 4. agregar archivos
    print("\nIngresa archivos a agregar. Escribe 'done' para terminar.")
    files = []
    while True:
        f = input("Archivo: ").strip()
        if f.lower() == "done":
            break
        files.append(f)

    if files:
        run(f"git add {' '.join(files)}", cwd=base_dir)
    else:
        print("No se agregaron archivos.")
        exit(0)

    # 5. commit
    commit_msg = input("\nMensaje del commit: ").strip()
    run(f"git commit -m '{commit_msg}'", cwd=base_dir)

    # 6. push
    run(f"git push -u origin {rama}", cwd=base_dir)

    # 7. eliminar .git
    borrar = input("\n¿Eliminar .git? (y/n): ").lower()
    if borrar == "y":
        run("rm -rf .git", cwd=base_dir)
        print("Directorio .git eliminado.")

    print("\n=== FIN DEL PROCESO ===")


if __name__ == "__main__":
    main()
