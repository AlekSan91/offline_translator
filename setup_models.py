# setup_models.py
import argostranslate.package
import subprocess
import sys
import os

print("Обновление индекса пакетов...")
argostranslate.package.update_package_index()
available_packages = argostranslate.package.get_available_packages()

# Скачиваем и устанавливаем нужные модели
pairs = [
    ("fr", "en"),
    ("en", "fr"),
    ("en", "ru"),
    ("ru", "en")
]


for from_code, to_code in pairs:
    print(f"Поиск пакета {from_code}->{to_code}...")
    package = next(
        filter(
            lambda x: x.from_code == from_code and x.to_code == to_code,
            available_packages
        )
    )
    print(f"Скачивание {from_code}->{to_code}...")
    downloaded_model_path = package.download()
    print(f"Установка {from_code}->{to_code}...")
    argostranslate.package.install_from_path(downloaded_model_path)
    print(f'Языковая пара {from_code}->{to_code} установлена')

print("Все запрошенные языковые пары установлены!")