import subprocess

a = 0
for i in range(1):
    subprocess.Popen("explorer.exe")
    a = i+1

print({}"As  janelas foram solicitadas!")