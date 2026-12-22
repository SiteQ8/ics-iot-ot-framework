# Access control

Who may do what in the plant, and how they show who they are. This page follows IEC 62443-2-1, NIST SP 800-82 Rev. 3, NERC CIP-004 and CIP-007.

The numbers are a place to start. Change them where your process needs others, and write down why.

## AC-01 Each role has only what it needs

| Role | May do | Where |
| --- | --- | --- |
| Operator | Watch, and acknowledge alarms | Level 2 |
| Senior operator | The same, and change set points | Level 2 |
| Engineer | Change programs and settings | Levels 1 to 3 |
| Administrator | Run the servers, the accounts and the network | Levels 2 to 3.5 |
| Vendor | Work on one named device while somebody watches | That device, for the hours agreed |
| Auditor | Read settings and logs | Level 3 |
| Emergency | Everything | Only when nobody else can work |

Look for an operator who can change a program, and for an engineer who works all day from an administrator account. Both are findings.

## AC-02 An account has a beginning and an end

- Somebody approves each account, by name and by role.
- People do not share accounts. Where a screen has to stay signed in for safety, write down who was on shift, and let that screen do nothing that needs an engineer.
- All accounts are read through every three months.
- A vendor's account ends with the work order.
- An account that nobody used for 90 days is turned off. Before you turn off a service account, find out what runs on it.

## AC-03 A second factor

| Way in | Second factor |
| --- | --- |
| From outside the plant | Always |
| Engineering station | Always. A smart card with a PIN works without the internet. |
| Administrator account | Always |
| Operator screen | Where it does not slow down the answer to an alarm. A badge with a PIN is quick. |
| Emergency account | Two people open it together |

Choose a factor that still works when the plant is cut off. A code sent to a phone does not reach a control room with no signal.

## AC-04 Powerful accounts are kept apart

- Their passwords are in a vault, and nobody knows them by heart.
- They are opened for a job and for its hours, then the password is changed.
- Their sessions go through the jump host, which records them.
- A service account works from one machine only.
- The vault has a copy on paper in a sealed envelope, because the vault can be down on the day you need it.

## AC-05 The door counts too

- The control room opens with a badge and a PIN, and the server room with a second factor.
- Visitors and vendors are not left alone.
- USB ports on operator and engineering stations are blocked. What has to come in on a stick is scanned on a machine that is not connected to the plant.
- Cabinets with controllers in them are locked, and somebody knows where the keys are.
- Cameras watch the rooms and the cabinets, and keep 90 days.

## References

- IEC 62443-2-1, security program requirements for asset owners
- NIST SP 800-82 Rev. 3, Guide to Operational Technology (OT) Security
- NERC CIP-004, personnel and training
- NERC CIP-007, system security management
