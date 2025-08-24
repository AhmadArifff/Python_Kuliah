import os
import shutil

# Folder utama
base_path = r"D:\Python_Kuliah"

# Telusuri semua folder di dalam base_path
for root, dirs, files in os.walk(base_path, topdown=True):
    for dir_name in dirs:
        if dir_name == ".ipynb_checkpoints":
            folder_path = os.path.join(root, dir_name)
            try:
                print(f"Menghapus: {folder_path}")
                shutil.rmtree(folder_path)  # hapus folder beserta isinya
            except Exception as e:
                print(f"Gagal menghapus {folder_path}: {e}")

print("Selesai! Semua folder .ipynb_checkpoints sudah dihapus.")
