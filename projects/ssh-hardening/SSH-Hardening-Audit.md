# SSH Hardening and Security Audit

## Environment
- OS: Ubuntu 22.04.5 LTS
- Service: OpenSSH Server
- Firewall: UFW

## Security Controls
- SSH service boot configuration: Disabled
- SSH runtime status: Active (running)
- SSH network exposure: Localhost only
- Public-key authentication: Enabled
- Password authentication: Disabled
- Root login: Disabled
- SSH listening address: Localhost only
- Firewall: Active
- Default incoming policy: Deny
- SSH service: Active

## Validation
- SSH configuration tested using sshd -t
- Public-key authentication successfully tested
- SSH service status verified
- Listening addresses verified
- UFW firewall rules inspected

## Conclusion
SSH was successfully configured for
localhost-only access using public-key
authentication and restrictive firewall rules.
