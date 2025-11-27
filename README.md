# Quickfetch
A lightweight system info fetch tool written in Python, bundled as an executable.  
Runs on **Windows, macOS, and Linux**.  
Supports **custom ASCII art** for maximum flex.

---

## Installation

### **Windows**
1. Download `quickfetch.exe`.
2. Create a folder for custom commands (recommended):
C:\Users<yourname>\bin
3. Put `quickfetch.exe` inside that folder.
4. Add the folder to your PATH:
- Press **Win + S**, search **Environment Variables**
- Open **Edit the system environment variables**
- Click **Environment Variables**
- Under **User Variables**, select `Path`
- Click **Edit → New**
- Add:
  ```
  C:\Users\<yourname>\bin
  ```
5. Restart cmd/PowerShell and run:
quickfetch


---

### **macOS**
1. Download `quickfetch` (no `.exe`).
2. Make it executable:
```bash
chmod +x quickfetch
```
3. Move it into a PATH folder:
```bash
sudo mv quickfetch /usr/local/bin/
```
4. Run:
```bash
quickfetch
```

Linux

1. Download the quickfetch binary.
2. Make executable:
```bash
chmod +x quickfetch
```
3. Move to /usr/local/bin:
```bash
sudo mv quickfetch /usr/local/bin/
```
4. Run:
```bash
quickfetch
```
**If your distro uses /opt/bin or ~/.local/bin, use that instead.**
## Custom ASCII Art

Quickfetch checks for a file named:

```txt
custom_ascii.txt
```


### How it works:

- If the file exists in the same directory as the executable, Quickfetch uses your custom ASCII.

- If not, it falls back to the built‑in OS logo.

How to add your own ASCII

1. Create a file called:

```txt
custom_ascii.txt
```


2. Paste any ASCII art you want.

3. Put the file in the same folder as the executable:

- Windows:
C:\Users\<yourname>\bin\custom_ascii.txt

- macOS/Linux:
Same directory where you placed the binary.

Example ASCII:

```text
   /\_/\  
  ( o.o ) 
   > ^ <  
```

Restart terminal → run:

```bash
quickfetch
```


Your custom ascii will appear next to the system info.

### Notes

- Built using Python + PyInstaller.

- Make sure you include psutil when building:

- pyinstaller --onefile --hidden-import=psutil quickfetch.py


To include custom ASCII in the EXE build:

```bash
pyinstaller --onefile --add-data "custom_ascii.txt;." quickfetch.py
```

### Troubleshooting

Quickfetch not running?

1. Reopen your terminal (PATH updates need a restart).

1. Make sure the binary has execute permissions (macOS/Linux).

Ensure custom_ascii.txt is in the correct directory.

MIT License

Copyright © 2025 CoolGuy158

Do whatever you want with the code.
