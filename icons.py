import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

desktop_path = Path(os.environ["USERPROFILE"]) / "Desktop"
icons_path = desktop_path / "3.1. Ярлыки восстановить" / "iconsPearle"
sort_folder_path = desktop_path / "Разобрать"

SKIP_ON_DESKTOP = {"Разобрать", "3.1. Ярлыки восстановить", "Projs"}


def log(msg: str) -> None:
    print(msg, flush=True)


def unique_dest_path(dest_dir: Path, name: str) -> Path:
    dest = dest_dir / name
    if not dest.exists():
        return dest
    path = Path(name)
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return dest_dir / f"{path.stem}_{stamp}{path.suffix}"


def move_to_sort(item: Path) -> None:
    dest = unique_dest_path(sort_folder_path, item.name)
    log(f"Перемещение: {item.name}...")
    shutil.move(str(item), str(dest))
    log(f"Перемещено в «Разобрать»: {item.name} -> {dest.name}")


def restore_icons(icons_names: set[str]) -> None:
    for icon in icons_path.iterdir():
        if not icon.is_file():
            continue
        dest = desktop_path / icon.name
        if dest.exists():
            log(f"Уже на рабочем столе, пропуск: {icon.name}")
            continue
        try:
            log(f"Восстановление: {icon.name}...")
            shutil.move(str(icon), str(dest))
            log(f"Восстановлен на рабочий стол: {icon.name}")
        except OSError as err:
            log(f"Не удалось восстановить «{icon.name}»: {err}")


def cleanup_desktop(icons_names: set[str]) -> None:
    for item in list(desktop_path.iterdir()):
        if item.name in icons_names or item.name in SKIP_ON_DESKTOP:
            continue
        try:
            move_to_sort(item)
        except OSError as err:
            log(f"Не удалось переместить «{item.name}»: {err}")
        except Exception as err:
            log(f"Не удалось переместить «{item.name}»: {err}")


def main() -> int:
    if not icons_path.is_dir():
        log(f"Папка с ярлыками не найдена: {icons_path}")
        return 1

    sort_folder_path.mkdir(exist_ok=True)
    icons_names = {f.name for f in icons_path.iterdir() if f.is_file()}

    restore_icons(icons_names)
    cleanup_desktop(icons_names)
    log("Работа завершена.")
    return 0


if __name__ == "__main__":
    exit_code = 0
    try:
        exit_code = main()
    except Exception as err:
        log(f"Критическая ошибка: {err}")
        exit_code = 1
    finally:
        try:
            sys.stdout.flush()
            sys.stderr.flush()
        except OSError:
            pass
    os._exit(exit_code)
