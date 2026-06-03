import os
import shutil
from pathlib import Path
# Путь к папке с иконками
icons_path = "C:\\Users\\Admin0\\Desktop\\iconsPearle"
print(os.listdir(icons_path))
# Путь к рабочему столу
desktop_path = os.environ['USERPROFILE'] + r'\Desktop'

# Путь к папке "Разобрать" на рабочем столе
sort_folder_path = desktop_path + r'\Разобрать'

# Создаем папку "Разобрать", если она еще не существует
if not os.path.exists(sort_folder_path):
    os.makedirs(sort_folder_path)

# Список всех файлов на рабочем столе
desktop_files = os.listdir(desktop_path)
print(desktop_files)
# Список всех иконок в папке Icons
icons_files = [f for f in os.listdir(icons_path) if os.path.isfile(os.path.join(icons_path, f))]
print(icons_files)
# Перебираем все файлы на рабочем столе и проверяем, есть ли они в папке Icons
for file in desktop_files:
    if file not in icons_files:
        print(file)
        # Если файла нет в папке Icons, перемещаем его в папку Разобрать
        try:
            shutil.move(os.path.join(desktop_path, file), sort_folder_path)
        except Exception as er:
            with open('errors.txt','w') as ef:
                ef.write(er)
# Перемещаем иконки из папки Icons на рабочий стол
for icon in icons_files:
    shutil.copy(os.path.join(icons_path, icon), desktop_path)