import sys
import subprocess
import os

# Автоматическая установка библиотек
def install_requirements():
    """Устанавливает необходимые библиотеки"""
    required_packages = {
        'transformers': 'transformers',
        'torch': 'torch',
    }
    
    installed = False
    for package_name, install_name in required_packages.items():
        try:
            __import__(package_name)
        except ImportError:
            print(f"📦 Установка {package_name}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", install_name, "-q"])
            installed = True
    
    if installed:
        print("✅ Все библиотеки установлены!\n")

