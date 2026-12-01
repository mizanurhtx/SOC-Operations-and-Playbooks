# Case 02 — Ransomware Simulation (Synthetic)

> **All data in this case is synthetic and fictional.** This is a simulated
> scenario for training: no real ransomware was executed and no real systems
> were encrypted. People, hosts, IPs (203.0.113.0/24), and domains are invented.

## Background

Fictional company: Example Corp. A simulated ransomware event on a file server
is used as a tabletop exercise. The scenario assumes EDR detected mass file
modification and blocked encryption before it completed.

## Initial Alert

- **14:02 UTC** — EDR alert: mass file modification behaviour on `FILESVR-02`
  (synthetic host), process `invoice-update.exe`, with a ransom-note file created.

## Timeline (UTC)

| Time | Event | Source |
|---|---|---|
| 13:40 | Phishing email with malicious attachment delivered to user R. Gomez | Email gateway (simulated) |
| 13:55 | Attachment opened; process chain starts | EDR (simulated) |
| 14:00 | Defence tampering attempt: shadow-copy deletion command observed | EDR (simulated) |
| 14:02 | EDR mass-encryption behaviour alert; process killed; host isolated | EDR |
| 14:05 | SEV-1 declared; incident commander engaged | Ticket INC-2026-0052 |
| 14:10 | Network segment containing FILESVR-02 isolated (commander approval) | Network ops |
| 14:25 | Scope: 1 server, 212 files modified before the block; no other hosts | EDR + file audit |
| 14:40 | Backup integrity check: last nightly backup intact and offline | Backup system |
| 15:30 | Attacker persistence search: none found beyond the initial process | EDR |
| 16:00 | Server rebuilt from known-good image | Infrastructure |
| 17:30 | 212 files restored from backup; integrity verified | Backup + EDR scan |
| 18:00 | Server returned to production; 14-day monitoring set | Ticket |

## Investigation Findings

- **Playbook used:** 04 (Ransomware Incident Response), with 03 (Malware) and
  10 (Critical Exploited Vulnerability) consulted.
- **MITRE ATT&CK:** T1566.001 (Phishing: Spearphishing Attachment), T1486
  (Data Encrypted for Impact), T1490 (Inhibit System Recovery), T1562.001
  (Impair Defenses: Disable or Modify Tools).
- **Simulated ransomware family:** unnamed in this exercise; the note file was
  `READ_ME_RESTORE.txt` (synthetic). No payment was considered.
- **Data exfiltration:** none found in the simulated network logs.
- **Root cause:** phishing attachment executed by a user with local write access
  to a shared drive.

## Lessons Learned

- EDR behavioural blocking (not just signature detection) is what stopped the
  encryption — the exercise validated the control's value.
- The 23-minute gap between attachment open and alert is the detection gap to
  close: add a detection for shadow-copy deletion attempts (feeds Project 2).
- Backup restore was tested end-to-end for the first time in six months; the
  restore took 90 minutes, which becomes the recovery-time baseline.
- Action: restrict write access to the shared drive to named groups, not
  "Authenticated Users".
