import subprocess

a = 0
for i in range(30):
    subprocess.Popen("explorer.exe")
    a = i+1

print(f"As {a} janelas foram solicitadas!")