# Role-Based Access Control (RBAC) & Cybersecurity Risk Assessment

## 📌 Project Overview
This project demonstrates the implementation of a Role-Based Access Control (RBAC) system combined with a cybersecurity risk assessment.  
It is designed to simulate real-world enterprise security and technology risk scenarios commonly addressed in consulting environments.

The project focuses on identifying access control risks, evaluating their business impact, and proposing security recommendations aligned with industry best practices.

---

## 🎯 Objectives
- Implement Role-Based Access Control to manage user permissions securely
- Analyze access-related cybersecurity risks due to over-privileged roles
- Evaluate risks using impact and likelihood scoring
- Generate structured risk reports similar to consulting deliverables
- Maintain audit logs for access validation activities

---

## 🛠️ Tools & Technologies
- **Programming Language:** Python 3
- **IDE:** PyCharm (Community / Professional)
- **Libraries Used:** Built-in Python libraries only (`csv`, `logging`)
- **Operating System:** Platform independent

---

## 🧩 Project Structure
rbac_cyber_project/

│

├── rbac_system.py # RBAC logic with interactive access validation and logging

├── risk_assessment.py # Cyber risk register, scoring, and CSV export

├── rbac_audit.log # Generated audit log file

├── risk_register.csv # Exported cybersecurity risk register

└── README.md # Project documentation


---

## 🔐 RBAC System Description
The RBAC system defines multiple user roles with predefined permissions across enterprise resources such as:
- User Database
- Financial Records
- Reports Dashboard
- System Configuration
- Audit Logs
- Customer Data

User access requests are validated interactively, and all access activities are recorded in an audit log to simulate enterprise security monitoring.

---

## ⚠️ Cybersecurity Risk Assessment
Identified risks are evaluated using:
- **Impact:** Low / Medium / High
- **Likelihood:** Low / Medium / High

Each risk is assigned a risk score calculated as:

Risk Score = Impact × Likelihood


Based on the score, risks are categorized as:
- **High Risk**
- **Medium Risk**
- **Low Risk**

A structured risk register is generated and exported as a CSV file, replicating consulting-style cybersecurity documentation.

---

## 🔍 Security Principles Applied
- **Least Privilege:** Users receive only necessary permissions
- **Identity & Access Management (IAM):** Role-based permission control
- **CIA Triad:**
  - Confidentiality
  - Integrity
  - Availability
- **Auditability:** Logging of access validation events

---

## ▶️ How to Run the Project
1. Open the project in **PyCharm**
2. Run `rbac_system.py` to view RBAC permissions and validate user access
3. Run `risk_assessment.py` to display the cybersecurity risk register and export the CSV report

---

## 📊 Project Outcomes
- Simulated enterprise-grade RBAC implementation
- Identified access control vulnerabilities and security risks
- Generated cybersecurity risk register and audit logs
- Strengthened understanding of technology risk and cybersecurity consulting practices

---



## 📝 Author
**K Shiva Charan Reddy**  
B.Tech – Electrical & Electronics Engineering  
Hyderabad
