"""Organiza arquivos por extensão. Simulação por padrão."""
import argparse
from pathlib import Path
import os


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--apply", action="store_true", help="Executa as mudanças.")
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error("Diretório inválido.")
    for source in sorted(root.iterdir()):
        if source.is_symlink() or not source.is_file() or not source.suffix:
            continue
        if source.resolve() == Path(__file__).resolve():
            continue
        folder = root / source.suffix[1:].lower()
        target = folder / source.name
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()) or os.path.lexists(target):
            print(f"IGNORADO (conflito): {target}")
            continue
        print(f"{source.name} -> {target.relative_to(root)}")
        if args.apply:
            try:
                folder.mkdir(exist_ok=True)
                if folder.is_symlink():
                    raise OSError("Diretório de destino é um link simbólico.")
                # Link exclusivo no destino: nunca substitui um arquivo existente.
                os.link(source, target)
                source.unlink()
            except OSError as exc:
                print(f"FALHA: {exc}")
    if not args.apply:
        print("Simulação. Use --apply para executar.")


if __name__ == "__main__":
    main()
