import os
import shutil
import subprocess
import ctypes
import sys

def admin():
    try:
        if ctypes.windll.shell32.IsUserAnAdmin():
            return
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
        sys.exit()
    except:
        sys.exit()

admin()

clean_paths = [
    "C:\\Windows\\Temp",
    "C:\\Windows\\Prefetch",
    "C:\\Windows\\SoftwareDistribution\\Download",
    os.path.join(os.environ.get('USERPROFILE'), 'AppData\\Local\\Temp'),
    os.path.join(os.environ.get('USERPROFILE'), 'AppData\\Local\\Microsoft\\Windows\\INetCache'),
]

def clean():
    print("=== 开始深度安全清理 ===")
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
    print("=== 清理完成 ===")

def startup():
    print("\n=== 开机启动项列表 ===")
    try:
        subprocess.run('wmic startup get Caption,Command', shell=True)
    except:
        print("获取失败")
        return
    print("\n输入启动项名称即可禁用（直接回车退出）")
    name = input("名称：").strip()
    if name:
        try:
            subprocess.run(f'wmic startup where Caption="{name}" call delete', shell=True)
            print("禁用成功！")
        except:
            print("禁用失败")

def main():
    os.system("title 纯净系统清理工具")
    os.system("mode con cols=60 lines=22")
    while True:
        print("\n===== 纯净系统清理工具 =====")
        print(" 1 一键深度清理")
        print(" 2 管理开机启动项")
        print(" 3 退出程序")
        print("==============================")
        choose = input("\n请输入序号：").strip()
        if choose == "1":
            clean()
        elif choose == "2":
            startup()
        elif choose == "3":
            break
        else:
            print("输入无效，请重新输入")

if __name__ == "__main__":
    main()
