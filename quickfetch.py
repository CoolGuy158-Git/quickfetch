################################
# Quickfetch                   #
# Under MIT license            #
# Copyright 2025 CoolGuy158-Git#
################################

import platform
import psutil
import os
import time

# Default ascii

windows_ascii = r"""
##########   ##########
##########   ##########
##########   ##########
##########   ##########

##########   ##########
##########   ##########
##########   ##########
##########   ##########
"""
linux_ascii = r"""
         nnnn_
        dGGGGMMb
       @p~qp~~qMb
       M|@||@) M|
       @,----.JM|
      JS^\__/  qKL
     dZP        qKRb
    dZP          qKKb
   fZP            SMMb
   HZM            MMMM
   FqM            MMMM
 __| ".        |\dS"qML
 |    `.       | `' \Zq
_)      \.___.,|     .'
\____   )MMMMMP|   .'
     `-'       `--' hjm
"""
macos_ascii = r"""
               ⣀⣀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⡿⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⣠⣤⣤⣤⣀⣀⠈⠋⠉⣁⣠⣤⣤⣤⣀⡀⠀⠀
⠀⢠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀
⣠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠋⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⠀⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀
⠹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⣀
⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁
⠀⠀⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠁⠀
⠀⠀⠀⠈⠙⢿⣿⣿⣿⠿⠟⠛⠻⠿⣿⣿⣿⡿⠋⠀⠀⠀
"""
ascii_logos = {
    "Windows": windows_ascii,
    "Linux": linux_ascii,
    "Darwin": macos_ascii
}
osname = platform.system()
osversion = platform.version()
release = platform.release()
cpu = platform.processor()
cpucount = psutil.cpu_count(logical=True)
ram_total = psutil.virtual_memory().total // (1024 ** 2)
disk_total = psutil.disk_usage('/').total // (1024 ** 3)
boot_time = psutil.boot_time()
uptime_seconds = time.time() - boot_time

hours, remainder = divmod(int(uptime_seconds), 3600)
minutes, seconds = divmod(remainder, 60)
info_text = f"""
OS: {osname} {osversion} {release}
CPU: {cpu} ({cpucount} cores)
RAM: {ram_total} MB
Disk: {disk_total} GB
Boot Time: {boot_time}
Uptime: {uptime_seconds}
"""
osinfo = info_text.strip("\n").split("\n")
ascii_file = "custom_ascii.txt"
if os.path.exists(ascii_file):
    with open(ascii_file, "r", encoding="utf-8") as f:
        ascii_art = f.read()
else:
    ascii_art = ascii_logos.get(osname, "OS logo not found")

ascii_lines = ascii_art.strip("\n").split("\n")

max_lines = max(len(ascii_lines), len(osinfo))
while len(ascii_lines) < max_lines:
    ascii_lines.append("")
while len(osinfo) < max_lines:
    osinfo.append("")

for a, i in zip(ascii_lines, osinfo):
    print(f"{a:25}  {i}")









