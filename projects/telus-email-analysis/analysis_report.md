# Detailed Analysis Report

## 1. Email Overview
An email was received claiming a data breach at TELUS Digital, offering identity protection services.

---

## 2. Domain Analysis

### cyberscout.com
- Created: 2000
- Registrar: CSC Corporate Domains
- Infrastructure: AWS
- Status: Legitimate

### mycybercentre.com
- Created: 2019
- Registrar: Amazon Registrar
- Infrastructure: Cloudflare CDN
- Status: Legitimate

---

## 3. DNS Findings

cyberscout.com resolved to multiple AWS IP addresses indicating load balancing.

mycybercentre.com resolved to Cloudflare IP addresses, indicating CDN protection.

---

## 4. HTTP Analysis

Command used:
curl -I https://mycybercentre.com

Findings:
- HTTP/2 403 (expected due to bot protection)
- Strong security headers present
- HTTPS enforced

---

## 5. Browser Verification

- SSL certificate valid
- Secure connection confirmed
- Domain matches expected structure

---

## 6. Risk Assessment

| Indicator | Result |
|----------|--------|
| Domain age | Legit |
| Infrastructure | Legit |
| SSL | Secure |
| Headers | Strong |
| Phishing signs | None |

---

## 7. Conclusion

The email and associated services were verified as legitimate. No malicious indicators were found.

---

## 8. Lessons Learned

- Always verify before trusting emails
- DNS + WHOIS are critical first steps
- Cloudflare presence does not imply legitimacy alone
- Security headers provide strong trust signals
