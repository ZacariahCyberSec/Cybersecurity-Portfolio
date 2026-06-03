# Email Threat Analysis & Domain Investigation – TELUS Data Breach Case

## 📌 Overview
This project documents a real-world cybersecurity investigation of a suspected phishing or breach notification email from TELUS Digital.

The goal was to determine whether the email and associated domains were legitimate or malicious using hands-on analysis tools in Termux.

---

## 🎯 Objectives
- Analyze email legitimacy
- Perform domain intelligence (WHOIS, DNS)
- Inspect HTTP headers and infrastructure
- Identify potential phishing indicators
- Provide a final security assessment

---

## 🛠 Tools Used
- Termux (Android)
- dig (DNS analysis)
- whois (domain investigation)
- curl (HTTP header inspection)
- Python (URL extraction)

---

## 🔍 Investigation Steps
1. Extracted domains from email
2. Performed DNS lookup using dig
3. Conducted WHOIS analysis
4. Inspected HTTP response headers
5. Verified SSL certificate and browser security
6. Assessed infrastructure (Cloudflare, AWS)

---

## 🚨 Key Findings
- cyberscout.com is a legitimate domain (established in 2000)
- mycybercentre.com is a legitimate domain (created in 2019)
- Both domains use enterprise infrastructure (AWS, Cloudflare)
- HTTPS and security headers properly configured
- No phishing indicators detected

---

## ✅ Final Verdict
The email was determined to be **legitimate**, associated with a real TELUS Digital data breach notification and CyberScout monitoring service.

---

## 🔐 Security Recommendations
- Always verify domains before clicking links
- Avoid password reuse
- Enable multi-factor authentication (MFA)
- Use manual URL navigation instead of email links

---

## 👨‍💻 Author
Tinashe Zacariah Nyandoro  
Cybersecurity Analyst (Entry-Level)
