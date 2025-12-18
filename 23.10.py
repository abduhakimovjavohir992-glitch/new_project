# venv
python -m venv myenv
myenv\Scripts\activate
source myenv/bin/activate
deactivate
pip install requests
pip list
pip freeze
pip freeze > requirements.txt
pip install -r requirements.txt

# 1) Venv
python -m venv myenv

# 2) Venv’ni faol
# Windows:
myenv\Scripts\activate
# macOS/Linux:
source myenv/bin/activate

# 3) Venv’ni toxta
deactivate

# 4) Kutubxona
pip install requests

# 5) O‘rnatilgan
pip list
# yoki
pip freeze

# 6) Kutubxonalarni requirements.txt
pip freeze > requirements.txt

# 7) requirements.txt
pip install -r requirements.txt

myenv_project/
│
├── myenv/                # Virtual environment (venv)
├── requirements.txt      # Kutubxonalar ro'yxati
└── venv_commands.txt     # Barcha buyruqlar tartib bilan

import os
import subprocess
import zipfile
import shutil

# asosiy papka
project_dir = "myenv_project"
venv_dir = os.path.join(project_dir, "myenv")
req_file = os.path.join(project_dir, "requirements.txt")
cmd_file = os.path.join(project_dir, "venv_commands.txt")

os.makedirs(project_dir, exist_ok=True)

# 1)
subprocess.run(["python", "-m", "venv", venv_dir])

# 2)
commands = """# 1) 
python -m venv myenv

# 2) Venv 
# Windows:
myenv\\Scripts\\activate
# macOS/Linux:
source myenv/bin/activate

# 3) Venv 
deactivate

# 4) Kutubxona 
pip install requests

# 5) Kutubxona
pip list
# yoki
pip freeze

# 6) requirements.txt 
pip freeze > requirements.txt

# 7) requirements.txt 
pip install -r requirements.txt
"""

with open(cmd_file, "w", encoding="utf-8") as f:
    f.write(commands)

# 3) Kutubxona
subprocess.run([os.path.join(venv_dir, "Scripts", "python"), "-m", "pip", "install", "--upgrade", "pip"])
subprocess.run([os.path.join(venv_dir, "Scripts", "pip"), "install", "requests"])

# 4) requirements.txt
with open(req_file, "w") as f:
    subprocess.run([os.path.join(venv_dir, "Scripts", "pip"), "freeze"], stdout=f)

# 5) Zip arxiv
zip_filename = "myenv_project.zip"
with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zipf:
    for foldername, subfolders, filenames in os.walk(project_dir):
        for filename in filenames:
            file_path = os.path.join(foldername, filename)
            zipf.write(file_path, os.path.relpath(file_path, project_dir))

print(f"\n✅ Tayyor! '{zip_filename}' fayli yaratildi.")

python setup_project.py
