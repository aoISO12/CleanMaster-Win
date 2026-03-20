import os
import shutil
import subprocess
import ctypes
import sys

def run_as_admin():
    try:
        if ctypes.windll.shell32.IsUserAnAdmin():
            return
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
        sys.exit()
    except:
        sys.exit()

run_as_admin()

clean_paths = [
    "C:\\Windows\\Temp",
    "C:\\Windows\\Prefetch",
    "C:\\Windows\\SoftwareDistribution\\Download",
    os.path.join(os.environ.get('USERPROFILE'), 'AppData\\Local\\Temp'),
    os.path.join(os.environ.get('USERPROFILE'), 'AppData\\Local\\Microsoft\\Windows\\INetCache'),
]

def clean_files():
    print("=== Starting Deep Clean ===")
    for path in clean_paths:
        if os.path.exists(path):
            for root, dirs, files in os.walk(path):
                for f in files:
                    try:
                        os.remove(os.path.join(root, f))
                    except:
                        pass
                for d in dirs:
                    try:
                        shutil.rmtree(os.path.join(root, d), ignore_errors=True)
                    except:
                        pass
    print("=== Clean Completed ===")

def manage_startup():
    print("\n=== Startup Items List ===")
    try:
        subprocess.run('wmic startup get Caption,Command', shell=True)
    except:
        print("Failed to get startup items")
        return
    print("\nEnter name to disable (Enter to exit)")
    name = input("Name: ").strip()
    if name:
        try:
            subprocess.run(f'wmic startup where Caption="{name}" call delete', shell=True)
            print("Disabled successfully!")
        except:
            print("Failed to disable")

def main():
    os.system("title CleanMaster-Win System Cleaner")
    os.system("mode con cols=60 lines=22")
    while True:
        print("\n===== CleanMaster-Win =====")
        print(" 1 Deep System Clean")
        print(" 2 Manage Startup Items")
        print(" 3 Exit")
        print("===========================")
        choose = input("\nEnter number: ").strip()
        if choose == "1":
            clean_files()
        elif choose == "2":
            manage_startup()
        elif choose == "3":
            break
        else:
            print("Invalid input")

if __name__ == "__main__":
    main()
