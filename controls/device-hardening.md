# Device hardening

Controllers, operator screens, engineering stations and connected devices. This page follows IEC 62443-4-2 and NIST SP 800-82 Rev. 3.

Try every step on a spare first, and apply it while the process is stopped. Keep the way back ready.

## DH-01 Controllers

- The password it was shipped with is changed, and the new one is in the vault.
- The program is protected against reading and writing.
- The key switch is on RUN, and the key is not in it.
- Services that nobody uses are off: web server, FTP, Telnet, SNMP.
- It accepts connections only from the SCADA server and the engineering station, where it can do that.
- The program and the firmware version are written down, and a copy of the program is in the backup. Compare the two after each visit.

What to look for with each maker. The names of the settings change with the model, so check them in its security guide.

| Maker | Look for |
| --- | --- |
| Siemens S7 | The protection level of the CPU, PUT/GET turned off, and a password on the program blocks |
| Rockwell Logix | The key switch on RUN, FactoryTalk Security, trusted slots, and CIP Security where the module has it |
| Schneider Modicon | The application password, the access control list, and FTP and the web server turned off |
| Emerson PACSystems, formerly GE | The access levels with their passwords, and OPC UA with its security on |
| Mitsubishi MELSEC | The remote password and the IP filter |

## DH-02 Operator screens and other Windows machines

- Only the programs that are on a list may run. In a plant this does more than antivirus software, because the machine hardly ever changes.
- No email, no browsing, and no way to the internet.
- The screen goes back to an operator account when an engineer leaves it.
- A locked screen must not hide an alarm. Where the operator has to see it at once, lock the room and not the screen.
- Services that nobody uses are off, Telnet and FTP before the others.
- Autorun is off, and USB storage is blocked.
- The time comes from the clock of the plant.
- The local firewall is on.

```powershell
# Services that an operator screen seldom needs. TlntSvr is Telnet and FTPSVC is FTP. Read the list before you run it.
$services = 'TlntSvr', 'FTPSVC', 'RemoteRegistry', 'SSDPSRV', 'upnphost', 'bthserv', 'DiagTrack', 'XblAuthManager', 'Spooler'
foreach ($name in $services) {
    if (Get-Service -Name $name -ErrorAction SilentlyContinue) {
        Stop-Service -Name $name -Force
        Set-Service -Name $name -StartupType Disabled
    }
}

# USB storage does not start. A keyboard and a mouse still work.
Set-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\USBSTOR' -Name Start -Value 4

# Who signed in, and who failed to
auditpol /set /category:"Logon/Logoff" /success:enable /failure:enable
auditpol /set /category:"Account Logon" /success:enable /failure:enable
```

`Spooler` prints the shift report in many control rooms. Take it out of the list if yours does.

## DH-03 Connected devices

Ask before you buy:

- Can its password be changed?
- Does it encrypt with TLS 1.2 or later?
- How long will the maker update it, and is that in writing?
- Does it work without the maker's cloud?
- Does it write a log?

Then, before it is connected:

1. Change the password.
2. Turn off what you do not use: UPnP, Bluetooth, Telnet, the cloud.
3. Update it.
4. Put it in a zone of its own that starts no connection into the plant.
5. Write it into the inventory, with an owner.

An MQTT broker that lets in only devices with a certificate:

```conf
# mosquitto.conf
listener 8883
allow_anonymous false

cafile /etc/mosquitto/certs/ca.crt
certfile /etc/mosquitto/certs/server.crt
keyfile /etc/mosquitto/certs/server.key
tls_version tlsv1.2

# the name in the certificate is the user name in the list of topics
require_certificate true
use_identity_as_username true
acl_file /etc/mosquitto/acl
```

## DH-04 The engineering station

Whoever holds it can change every controller, so it is guarded like one.

- It is used for nothing else, and it is not a laptop that goes home.
- It reaches only the controllers of its own area.
- Its project files are in the backup, and so is an image of the machine.
- A change is made for a work order, by two people when it concerns safety.
- It is locked away or watched when nobody works on it.

## DH-05 Firmware

- Take it from the maker's own site, and compare its checksum or its signature.
- Try it on a spare of the same model.
- Know the way back before you begin. Some controllers cannot return to an older version.
- Subscribe to the advisories of your makers, and to those that CISA publishes for industrial systems.
- An update that can wait for the next stop waits for it. Until then, close the port.

## References

- IEC 62443-4-2, technical security requirements for components
- NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security
- CIS Benchmarks for Windows and Linux
