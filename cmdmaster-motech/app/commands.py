"""
CMD Master command bank.

Contains 300+ real Windows command-line entries organized by category.
Used to build typing rounds for every training mode.
"""

COMMANDS = {
    "files": [
        "dir", "dir /a", "dir /s", "dir /b", "dir /w", "dir /o:n", "dir /p",
        "type file.txt", "copy file.txt backup.txt", "copy *.txt d:\\backup",
        "move file.txt d:\\archive", "del file.txt", "del /f file.txt", "del /q *.tmp",
        "erase file.txt", "ren old.txt new.txt", "rename report.docx report_final.docx",
        "attrib file.txt", "attrib +r file.txt", "attrib -r -h file.txt", "attrib +h secret.txt",
        "fc file1.txt file2.txt", "comp file1.txt file2.txt", "find \"error\" log.txt",
        "findstr /i \"error\" log.txt", "findstr /s /i \"TODO\" *.py", "more file.txt",
        "sort file.txt", "sort /r file.txt", "clip < file.txt", "print file.txt",
        "tree", "tree /f", "tree /a", "xcopy source dest /e /h /c /i",
        "xcopy report.docx d:\\backup /y", "robocopy c:\\src d:\\dst /mir",
        "robocopy c:\\src d:\\dst /e /z /r:3", "fsutil file createnew file.txt 1000",
    ],
    "folders": [
        "mkdir project", "md project\\src", "rmdir project", "rd /s /q project",
        "cd project", "cd..", "cd\\", "cd /d d:\\projects", "pushd d:\\projects",
        "popd", "dir /ad", "rd project", "move project d:\\archive",
        "attrib +h project", "attrib -h project", "compact /c project",
        "compact /u project", "cacls project", "icacls project /grant Users:F",
        "icacls project /reset", "tree project /f", "xcopy project d:\\backup /e /i",
        "robocopy project d:\\backup /e", "chkntfs project", "subst z: d:\\projects",
        "subst z: /d",
    ],
    "system": [
        "systeminfo", "hostname", "whoami", "whoami /all", "whoami /groups",
        "whoami /priv", "ver", "vol", "date /t", "time /t", "set", "set PATH",
        "path", "echo %PATH%", "echo %USERNAME%", "echo %COMPUTERNAME%",
        "tasklist", "tasklist /v", "tasklist /svc", "taskkill /im notepad.exe",
        "taskkill /pid 1234 /f", "shutdown /s /t 0", "shutdown /r /t 0",
        "shutdown /a", "shutdown /l", "shutdown /h", "logoff", "cls", "exit",
        "help", "help dir", "sfc /scannow", "sfc /verifyonly", "dism /online /cleanup-image /restorehealth",
        "dism /online /cleanup-image /checkhealth", "msconfig", "control panel",
        "control userpasswords2", "powercfg /list", "powercfg /energy", "driverquery",
    ],
    "network": [
        "ipconfig", "ipconfig /all", "ipconfig /release", "ipconfig /renew",
        "ipconfig /flushdns", "ipconfig /displaydns", "ipconfig /registerdns",
        "ping 127.0.0.1", "ping -t 8.8.8.8", "ping -n 10 google.com",
        "ping -l 1500 192.168.1.1", "tracert google.com", "tracert -d 8.8.8.8",
        "pathping google.com", "netstat -a", "netstat -an", "netstat -ano",
        "netstat -b", "netstat -r", "netstat -e", "nslookup google.com",
        "nslookup -type=mx google.com", "arp -a", "arp -d", "route print",
        "route add 192.168.1.0 mask 255.255.255.0 192.168.1.1", "route delete 192.168.1.0",
        "netsh interface show interface", "netsh wlan show profiles",
        "netsh wlan show profile name=\"WiFi\" key=clear", "netsh interface ip show config",
        "netsh advfirewall show allprofiles", "netsh advfirewall set allprofiles state on",
        "netsh advfirewall firewall add rule name=\"Open80\" dir=in action=allow protocol=TCP localport=80",
        "getmac", "getmac /v", "net use", "net use z: \\\\server\\share",
        "net use z: /delete", "net view", "net view \\\\server", "telnet 192.168.1.1 80",
        "ftp ftp.example.com",
    ],
    "disk": [
        "diskpart", "list disk", "select disk 0", "list partition", "select partition 1",
        "create partition primary", "delete partition", "format fs=ntfs quick",
        "assign letter=e", "clean", "convert gpt", "convert mbr", "exit",
        "chkdsk", "chkdsk /f", "chkdsk /r", "chkdsk c: /f /r", "format e: /fs:ntfs",
        "format e: /q", "fsutil fsinfo drives", "fsutil volume diskfree c:",
        "vssadmin list shadows", "vssadmin create shadow /for=c:", "wmic diskdrive list brief",
        "wmic logicaldisk get name,freespace,size", "defrag c: /o", "defrag c: /a",
        "cipher /w:c:\\",
    ],
    "services": [
        "sc query", "sc query state= all", "sc queryex type= service", "sc start spooler",
        "sc stop spooler", "sc config spooler start= auto", "sc config spooler start= disabled",
        "sc delete spooler", "sc create MyService binPath= C:\\svc.exe", "net start",
        "net start spooler", "net stop spooler", "net stop spooler /y",
        "services.msc", "tasklist /svc", "wmic service list brief",
        "wmic service where name='Spooler' get state", "sc getdisplayname spooler",
        "sc getkeyname \"Print Spooler\"", "sc failure spooler reset= 0 actions= restart/5000",
        "schtasks /query", "schtasks /query /fo list /v", "schtasks /create /tn Task /tr notepad.exe /sc daily",
        "schtasks /delete /tn Task /f", "schtasks /run /tn Task",
    ],
    "registry": [
        "regedit", "reg query HKLM\\Software", "reg query HKCU\\Environment",
        "reg add HKCU\\Environment /v TEST /t REG_SZ /d value", "reg delete HKCU\\Environment /v TEST /f",
        "reg export HKLM\\Software backup.reg", "reg import backup.reg",
        "reg copy HKLM\\Software HKLM\\SoftwareBackup /s", "reg compare HKLM\\Software HKCU\\Software",
        "reg save HKLM\\SAM sam.hiv", "reg restore HKLM\\SAM sam.hiv", "reg unload HKLM\\TempHive",
        "reg load HKLM\\TempHive c:\\hive.dat", "regsvr32 file.dll", "regsvr32 /u file.dll",
        "reg query HKLM\\System\\CurrentControlSet\\Services", "reg add HKLM\\System\\CurrentControlSet\\Control",
        "reg flags HKCU\\Environment query", "reg query HKCR\\.txt", "reg query HKU",
        "reg query HKLM\\Hardware",
    ],
    "users": [
        "net user", "net user John", "net user John P@ssw0rd /add", "net user John /delete",
        "net user John /active:no", "net user John /active:yes", "net user John /expires:never",
        "net user John *", "net localgroup", "net localgroup administrators",
        "net localgroup administrators John /add", "net localgroup administrators John /delete",
        "net accounts", "net accounts /minpwlen:8", "net accounts /maxpwage:90",
        "net session", "net session /delete", "net share", "net share Docs=c:\\Docs",
        "net share Docs /delete", "whoami /user", "query user", "logoff 1",
        "runas /user:Administrator cmd", "cmdkey /list",
    ],
    "security": [
        "cipher", "cipher /e", "cipher /d", "cipher /w:c:\\temp",
        "icacls file.txt", "icacls file.txt /grant John:F", "icacls file.txt /deny John:W",
        "icacls file.txt /remove John", "icacls file.txt /reset", "takeown /f file.txt",
        "takeown /f folder /r /d y", "secedit /export /cfg secpolicy.cfg",
        "secedit /configure /db secpolicy.sdb /cfg secpolicy.cfg", "gpupdate",
        "gpupdate /force", "gpresult /r", "gpresult /h report.html", "auditpol /get /category:*",
        "netsh advfirewall show currentprofile", "netsh advfirewall firewall show rule name=all",
        "bitlocker /status", "manage-bde -status", "manage-bde -on c:", "manage-bde -off c:",
        "wevtutil qe Security /c:5 /rd:true /f:text",
    ],
    "active_directory": [
        "dsquery user", "dsquery user -name John*", "dsquery computer", "dsquery group",
        "dsquery ou", "dsadd user \"CN=John,OU=Users,DC=corp,DC=com\"", "dsmod user John -pwd P@ss1",
        "dsrm \"CN=John,OU=Users,DC=corp,DC=com\"", "dsget user John -memberof",
        "net group \"Domain Admins\" /domain", "net group \"Domain Admins\" John /add /domain",
        "net user John /domain", "net user John /add /domain", "gpupdate /force /target:computer",
        "gpresult /r /scope:computer", "repadmin /replsummary", "repadmin /showrepl",
        "dcdiag", "dcdiag /v", "dcdiag /test:dns", "ntdsutil", "nltest /dsgetdc:corp.com",
        "nltest /domain_trusts", "whoami /fqdn", "setspn -l John", "adfind -f objectclass=user",
    ],
    "windows_server": [
        "dism /online /get-features", "dism /online /enable-feature /featurename:DHCPServer",
        "dism /online /disable-feature /featurename:IIS-WebServer",
        "powershell Install-WindowsFeature -Name DHCP", "powershell Get-WindowsFeature",
        "powershell Get-WindowsFeature | where Installed", "wf.msc", "dcpromo",
        "netdom join computer /domain:corp.com /userd:admin /passwordd:*",
        "netdom query fsmo", "netdom renamecomputer server1 /newname:server2",
        "wbadmin start backup -backuptarget:d: -include:c:", "wbadmin get versions",
        "wbadmin start systemstaterecovery -version:01/01/2026-12:00",
        "diskshadow", "clussvc", "cluster /cluster:cluster1 /prop",
        "iisreset", "iisreset /restart", "iisreset /stop", "appcmd list sites",
        "appcmd start site /site.name:\"Default Web Site\"", "certutil -store My",
        "certutil -addstore Root cert.cer", "vssadmin list writers",
    ],
    "powershell": [
        "Get-Process", "Get-Process | Sort-Object CPU -Descending", "Stop-Process -Name notepad",
        "Get-Service", "Get-Service | Where-Object {$_.Status -eq 'Running'}", "Start-Service Spooler",
        "Stop-Service Spooler", "Restart-Service Spooler", "Get-ChildItem", "Get-ChildItem -Recurse",
        "Get-Content file.txt", "Set-Content file.txt -Value 'hello'", "Get-Location", "Set-Location C:\\",
        "Copy-Item file.txt backup.txt", "Move-Item file.txt d:\\archive", "Remove-Item file.txt",
        "New-Item -Path folder -ItemType Directory", "Get-Item file.txt", "Test-Path file.txt",
        "Get-EventLog -LogName System -Newest 10", "Get-WinEvent -LogName Application",
        "Get-NetIPAddress", "Get-NetAdapter", "Test-Connection google.com", "Test-NetConnection google.com -Port 443",
        "Get-NetTCPConnection", "Get-DnsClientCache", "Clear-DnsClientCache",
        "Get-LocalUser", "New-LocalUser -Name John", "Remove-LocalUser -Name John",
        "Add-LocalGroupMember -Group Administrators -Member John",
        "Get-ADUser -Filter *", "New-ADUser -Name John -Enabled $true", "Get-ADGroup -Filter *",
        "Get-ExecutionPolicy", "Set-ExecutionPolicy RemoteSigned", "Get-Help Get-Process",
        "Get-Module -ListAvailable", "Import-Module ActiveDirectory", "Invoke-WebRequest -Uri https://example.com",
        "Invoke-RestMethod -Uri https://api.example.com", "Get-ComputerInfo",
        "Get-Volume", "Get-Disk", "Get-Partition", "Restart-Computer -Force",
    ],
    "recovery": [
        "bootrec /fixmbr", "bootrec /fixboot", "bootrec /rebuildbcd", "bootrec /scanos",
        "bcdedit", "bcdedit /enum", "bcdedit /set {default} bootmenupolicy legacy",
        "bcdboot c:\\windows", "sfc /scannow", "dism /online /cleanup-image /restorehealth",
        "chkdsk c: /f /r /x", "rstrui", "reagentc /info", "reagentc /enable",
        "reagentc /boottore", "wbadmin start recovery -version:01/01/2026-12:00 -itemtype:volume",
        "diskpart clean", "recimg /createimage d:\\image", "shutdown /r /o /t 0",
    ],
    "troubleshooting": [
        "sfc /scannow", "dism /online /cleanup-image /scanhealth", "chkdsk /scan",
        "eventvwr", "wevtutil el", "wevtutil qe System /c:10 /rd:true /f:text",
        "msinfo32", "perfmon", "resmon", "mdsched", "verifier /query",
        "netsh winsock reset", "netsh int ip reset", "ipconfig /flushdns",
        "sc query wuauserv", "net stop wuauserv", "net start wuauserv",
        "powercfg /batteryreport", "powercfg /sleepstudy",
    ],
}


def get_all_commands():
    """Return a flat list of {command, category} dicts for every command."""
    flat = []
    for category, items in COMMANDS.items():
        for cmd in items:
            flat.append({"command": cmd, "category": category})
    return flat


def get_commands_by_categories(categories):
    """Return command strings for the requested list of category keys."""
    flat = []
    for category in categories:
        flat.extend(COMMANDS.get(category, []))
    return flat


# Maps public training modes to the underlying command categories used to build a round.
MODE_CATEGORY_MAP = {
    "beginner": ["files", "folders", "system"],
    "intermediate": ["system", "network", "disk", "services"],
    "advanced": ["registry", "security", "troubleshooting", "recovery"],
    "networking": ["network"],
    "active_directory": ["active_directory"],
    "windows_server": ["windows_server"],
    "powershell": ["powershell"],
    "mixed": list(COMMANDS.keys()),
}


def get_commands_for_mode(mode):
    """Return the command pool for a given training mode key."""
    categories = MODE_CATEGORY_MAP.get(mode, MODE_CATEGORY_MAP["mixed"])
    pool = get_commands_by_categories(categories)
    return pool if pool else get_commands_by_categories(["files"])


TOTAL_COMMAND_COUNT = sum(len(v) for v in COMMANDS.values())
