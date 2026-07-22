import os
import shutil
import subprocess
from datetime import datetime
import zipfile

# ====== CONFIG ======
version = "v1.0.0"
release_folder = f"release/{version}"
zip_name = f"SigmaMonitoring_{version}.zip"
spec_file = "main.spec"
build_dir = "build"

# ====== CLEAN PREVIOUS RELEASE ======
if os.path.exists(release_folder):
    print(f"Cleaning previous release folder: {release_folder}")
    shutil.rmtree(release_folder)

# # ====== CLEAN PREVIOUS ZIP ======
# if os.path.exists(zip_name):
#     print(f"Removing old zip: {zip_name}")
#     os.remove(zip_name)

# ====== BUILD THE APP ======
print(f"Building {spec_file} to {release_folder}")
subprocess.run([
    "pyinstaller",
    spec_file,
    "--clean",
    f"--distpath={release_folder}",
    f"--workpath={build_dir}"
], check=True)

# ====== ZIP THE RELEASE FOLDER ======
# print(f"Zipping folder: {release_folder} → {zip_name}")
# with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
#     for root, _, files in os.walk(release_folder):
#         for file in files:
#             filepath = os.path.join(root, file)
#             arcname = os.path.relpath(filepath, release_folder)
#             zipf.write(filepath, arcname)

print("✅ Build and zip complete.")
