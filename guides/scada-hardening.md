# Hardening a SCADA server

One server, from beginning to end: a Windows machine with the SCADA software, its SQL Server and an OPC UA server. It carries out the controls [DH-02](../controls/device-hardening.md), [AC-02](../controls/access-control.md) and [NS-02](../controls/network-security.md).

Do it on a copy first. Then do it on the standby server, let that one take over for a week, and only then do the other. The commands run in PowerShell as an administrator, and the addresses in them are examples.

## 1. Write down what is there

```powershell
New-Item -ItemType Directory -Path C:\Before -Force | Out-Null
Get-ComputerInfo                          | Out-File C:\Before\computer.txt
Get-Service                               | Out-File C:\Before\services.txt
Get-NetTCPConnection                      | Out-File C:\Before\connections.txt
Get-LocalUser                             | Out-File C:\Before\users.txt
Get-LocalGroupMember -Group Administrators | Out-File C:\Before\administrators.txt
Get-CimInstance Win32_StartupCommand      | Out-File C:\Before\startup.txt
Get-ScheduledTask                         | Out-File C:\Before\tasks.txt
netsh advfirewall export C:\Before\firewall.wfw
```

Ask the vendor of the SCADA software for its list of services, ports and folders. Where that list and this page disagree, the list is right.

Then make an image of the machine and a backup of the project and the database, and restore both somewhere else. A backup that nobody has restored is a hope.

## 2. Accounts

```powershell
Disable-LocalUser -Name Guest
Get-LocalUser | Select-Object Name, Enabled, LastLogon, PasswordLastSet
```

- Give the SCADA service an account of its own that cannot sign in to a screen.
- Let Windows LAPS change the password of the local administrator, or keep it in the vault.
- Take out of the administrators group everybody who only watches.

## 3. Services

`TlntSvr` is Telnet and `FTPSVC` is FTP. Take either of them out of the list if a machine in the plant still depends on it, and write down which.

```powershell
$services = 'TlntSvr', 'FTPSVC', 'RemoteRegistry', 'SSDPSRV', 'upnphost', 'SharedAccess', 'MapsBroker', 'lfsvc', 'WSearch'
foreach ($name in $services) {
    if (Get-Service -Name $name -ErrorAction SilentlyContinue) {
        Stop-Service -Name $name -Force
        Set-Service -Name $name -StartupType Disabled
    }
}
```

Start the server again, and let an operator work with it for a shift before you go on.

## 4. Firewall

What the server needs, and nothing more:

| From | To | Port | |
| --- | --- | --- | --- |
| Operator screens | SCADA server | TCP 4840, or the port of the software | In |
| Jump host | SCADA server | TCP 3389 | In |
| SCADA server | Controllers | TCP 102, 502 or 44818, whichever they use | Out |
| SCADA server | Historian | The port of the historian | Out |
| SCADA server | Time and log servers | UDP 123, and the port of the log server | Out |

```powershell
New-NetFirewallRule -DisplayName 'OPC UA from the screens' -Direction Inbound -Protocol TCP -LocalPort 4840 -RemoteAddress 192.0.2.0/27 -Action Allow
New-NetFirewallRule -DisplayName 'RDP from the jump host'  -Direction Inbound -Protocol TCP -LocalPort 3389 -RemoteAddress 198.51.100.10 -Action Allow
Set-NetFirewallProfile -Profile Domain, Private, Public -Enabled True -DefaultInboundAction Block -LogAllowed True -LogBlocked True
```

Leave the outgoing side open for a week and read the log, which is `C:\Windows\System32\LogFiles\Firewall\pfirewall.log`. Then write the outgoing rules from what you saw, and block the rest with `-DefaultOutboundAction Block`.

Windows comes with rules of its own that let things in. Read them with `Get-NetFirewallRule -Direction Inbound -Enabled True`, and turn off what you do not need.

## 5. SQL Server

```sql
-- functions that a SCADA database does not need
EXEC sp_configure 'show advanced options', 1;
RECONFIGURE;
EXEC sp_configure 'xp_cmdshell', 0;
EXEC sp_configure 'Ole Automation Procedures', 0;
EXEC sp_configure 'Ad Hoc Distributed Queries', 0;
RECONFIGURE;
```

```sql
-- an account that can only read, for the reports of the offices
CREATE LOGIN [PLANT\report-reader] FROM WINDOWS;
USE Historian;   -- the name of your database
CREATE USER [PLANT\report-reader] FOR LOGIN [PLANT\report-reader];
ALTER ROLE db_datareader ADD MEMBER [PLANT\report-reader];
```

```sql
-- who signed in, and who failed to. Make the folder first.
USE master;
CREATE SERVER AUDIT PlantAudit TO FILE (FILEPATH = 'D:\Audit\', MAXSIZE = 100 MB, MAX_ROLLOVER_FILES = 20);
CREATE SERVER AUDIT SPECIFICATION PlantSignIns FOR SERVER AUDIT PlantAudit
    ADD (FAILED_LOGIN_GROUP),
    ADD (SUCCESSFUL_LOGIN_GROUP),
    ADD (SERVER_PRINCIPAL_CHANGE_GROUP)
    WITH (STATE = ON);
ALTER SERVER AUDIT PlantAudit WITH (STATE = ON);
```

Some SCADA products use `xp_cmdshell` or the CLR themselves. Ask the vendor before you turn either off.

## 6. OPC UA server

Each product has its own screen for this. Look for these settings:

- The only endpoint left is `Basic256Sha256` or newer, with `SignAndEncrypt`. The endpoint `None` is gone.
- Anonymous users are off.
- A certificate that nobody accepted by hand is refused.
- Certificates have keys of 2048 bits or more, and no SHA-1.
- The number of sessions has a limit.
- Auditing is on.

## 7. See that everything still works

```powershell
# from an operator screen: the first answers, the second does not
Test-NetConnection -ComputerName 192.0.2.40 -Port 4840
Test-NetConnection -ComputerName 192.0.2.40 -Port 3389
```

With an operator at the screen:

- Every controller shows live values, and a set point can be changed.
- An alarm shows, sounds and can be acknowledged.
- The historian is still writing.
- The standby server takes over, and gives back.
- A session from the jump host works. One from the offices does not.
- The logs arrive at the log server.
- A backup runs through.

Operations signs that it works. Until then the change is not finished.

## If something stops working

1. Put back the last thing you changed, and nothing else.
2. For a service: `Set-Service -Name NAME -StartupType Automatic`, then `Start-Service -Name NAME`.
3. For the firewall: `netsh advfirewall import C:\Before\firewall.wfw`. Do not use `reset`, because it also takes out the rules of the SCADA software.
4. If that does not help, let the standby server take over and restore the image.
5. Write down what it was, so that the next server is spared it.

## References

- NIST SP 800-82 Rev. 3, section 6, for each safeguard and what is different about it in a plant
- IEC 62443-3-3, system security requirements
- CIS Benchmarks for Windows Server and SQL Server
- The security guide of your SCADA software
