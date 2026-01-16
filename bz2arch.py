#!/usr/bin/env python3
import argparse
import bz2
import os
import tarfile
import tempfile
import time
from pathlib import Path

BUFFER_SIZE = 1024 * 1024


def progress_bar(done, total, width=40):
    ratio = min(done / total, 1.0)
    filled = int(ratio * width)
    bar = "#" * filled + "-" * (width - filled)
    percent = int(ratio * 100)
    print(f"\r[{bar}] {percent:3d}%", end="", flush=True)


def compress_bz2(src: Path, dst: Path):
    total = src.stat().st_size
    done = 0
    with open(src, "rb") as fin, bz2.open(dst, "wb") as fout:
        while chunk := fin.read(BUFFER_SIZE):
            fout.write(chunk)
            done += len(chunk)
            progress_bar(done, total)
    print()


def decompress_bz2(src: Path, dst: Path):
    with bz2.open(src, "rb") as fin, open(dst, "wb") as fout:
        while chunk := fin.read(BUFFER_SIZE):
            fout.write(chunk)


def make_tar(dir_path: Path) -> Path:
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".tar")
    tmp.close()
    with tarfile.open(tmp.name, "w") as tar:
        tar.add(dir_path, arcname=dir_path.name)
    return Path(tmp.name)


def extract_tar(tar_path: Path, target_dir: Path):
    with tarfile.open(tar_path, "r") as tar:
        tar.extractall(target_dir)


def main():
    parser = argparse.ArgumentParser(
        description="Консольный архиватор / распаковщик (bz2)"
    )
    parser.add_argument("source")
    parser.add_argument("target")
    parser.add_argument("--benchmark", action="store_true")

    args = parser.parse_args()
    start = time.perf_counter()

    src = Path(args.source)
    dst = Path(args.target)

    # Archiving
    if src.is_dir():
        if not dst.name.endswith(".tar.bz2"):
            raise SystemExit("Для директорий используйте расширение .tar.bz2")

        tar_path = make_tar(src)
        compress_bz2(tar_path, dst)
        tar_path.unlink()

    elif src.is_file() and not src.suffix == ".bz2":
        if dst.suffix != ".bz2":
            raise SystemExit("Для файлов используйте расширение .bz2")
        compress_bz2(src, dst)

    # Unpacking
    elif src.suffix == ".bz2":
        dst.mkdir(parents=True, exist_ok=True)

        with tempfile.NamedTemporaryFile(delete=False, suffix=".tar") as tmp:
            tmp_tar = Path(tmp.name)

        decompress_bz2(src, tmp_tar)

        if src.name.endswith(".tar.bz2"):
            extract_tar(tmp_tar, dst)
            tmp_tar.unlink()
        else:
            final_file = dst / src.stem
            tmp_tar.rename(final_file)

    else:
        raise SystemExit("Неподдерживаемый формат")

    if args.benchmark:
        print(f"Время выполнения: {time.perf_counter() - start:.3f} сек")


if __name__ == "__main__":
    main()
