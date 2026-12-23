
# USBGuard Implementation and Removable Media Access Control

**Platform:** Ubuntu 22.04 LTS  
**Security Tool:** USBGuard  
**Category:** Linux Endpoint Security | Blue Team  
**Project Type:** Hands-on Security Lab  
**Status:** Completed

## 1. Project Overview

This project demonstrates the implementation and testing of USBGuard on Ubuntu Linux to control removable USB device access.

USBGuard is a Linux security framework that uses device attributes and policy rules to determine whether USB devices are authorized to interact with the system.

The objective was to identify a USB storage device, examine its authorization status, temporarily authorize it for testing, and subsequently block it.

## 2. Project Objectives

- Understand USB device authorization and access control.
- Identify connected USB devices.
- Inspect USBGuard device policies.
- Test temporary device authorization.
- Block an unauthorized removable storage device.
- Verify device blocking through Linux system utilities.

## 3. Tools and Technologies

- Ubuntu Linux 22.04
- USBGuard
- Linux Terminal
- Bash
- lsblk
- findmnt

## 4. Practical Implementation

### Step 1: Inspect USBGuard Configuration

```bash
sudo usbguard get-parameter ImplicitPolicyTarget
sudo usbguard get-parameter InsertedDevicePolicy
```

### Step 2: Identify Connected USB Devices

```bash
sudo usbguard list-devices
```

The output identified the SanDisk Cruzer Blade as device ID 15.

### Step 3: Inspect Storage Devices

```bash
lsblk
```

The USB storage device appeared as `/dev/sdb`, with its partition mounted under `/media/zacariah/UBUNTU 22_0`.

### Step 4: Test Device Authorization

```bash
sudo usbguard allow-device 15
```

This temporarily authorized the device for the test.

### Step 5: Block the USB Device

```bash
sudo usbguard block-device 15
```

This instructed USBGuard to block the identified device.

### Step 6: Verify USBGuard Status

```bash
sudo usbguard list-devices
```

The output confirmed:

```text
15: block id 0781:5567
name "Cruzer Blade"
```

### Step 7: Verify Storage Visibility

```bash
lsblk
```

The previously detected USB storage device was no longer listed.

### Step 8: Verify Active Mount Points

```bash
findmnt | grep -i sdb
```

No matching mount entry was returned.

## 5. Results and Observations

| Test | Result |
|---|---|
| USB device identification | Successful |
| USBGuard device listing | Successful |
| Temporary authorization | Successful |
| USB device blocking | Successful |
| Storage visibility verification | Successful |
| Mount-point verification | No matching entry |

## 6. Security Significance

Controlling removable media is an important endpoint security measure.

Unauthorized USB devices can introduce malware, facilitate unauthorized data transfers, or provide an avenue for data exfiltration.

USBGuard helps organizations enforce removable-media access policies.

This project demonstrates practical knowledge of:

- Endpoint security controls.
- Linux system administration.
- USB device access management.
- Removable media security.
- Security policy enforcement.
- Basic endpoint hardening.

## 7. Lessons Learned

During this exercise, I gained practical experience in identifying USB devices, inspecting device authorization policies, applying access-control decisions, and validating the resulting system state.

I also learned the importance of distinguishing between USB device authorization and filesystem mounting.

## 8. Conclusion

The USBGuard implementation and testing exercise was completed in a controlled personal lab environment.

The test SanDisk Cruzer Blade was placed in the blocked state, and subsequent system checks showed no matching active mount entry or storage device listing.

This exercise strengthened my understanding of Linux endpoint security and removable-media access control.

**Author:** Zacariah  
**GitHub:** ZacariahCyberSec  
**Focus:** Cybersecurity | Blue Team | Linux Endpoint Security

---

*Disclaimer: This project was conducted in a controlled personal lab environment for educational purposes. No unauthorized devices or systems were targeted.*
