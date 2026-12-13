"""Renomeia arquivos por extensão, adicionando um prefixo."""
import argparse
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--extension", required=True)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error("Diretório inválido.")
    if not args.prefix or any(c in args.prefix for c in '/\\:*?"<>|') or any(ord(c) < 32 for c in args.prefix):
        parser.error("Prefixo inválido.")
    extension = "." + args.extension.lstrip(".").lower()
    if extension == ".":
        parser.error("Extensão inválida.")
    for source in sorted(root.iterdir()):
        if source.is_symlink() or not source.is_file() or source.suffix.lower() != extension:
            continue
        if source.resolve() == Path(__file__).resolve() or source.name.startswith(args.prefix):
            continue
        target = source.with_name(args.prefix + source.name)
        if os.path.lexists(target):
            print(f"IGNORADO (conflito): {target.name}")
            continue
        print(f"{source.name} -> {target.name}")
        if args.apply:
            try:
                os.link(source, target)
                source.unlink()
            except OSError as exc:
                print(f"FALHA: {exc}")
    if not args.apply:
        print("Simulação. Use --apply para executar.")


if __name__ == "__main__":
    main()
