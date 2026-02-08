# risk_assessment.py
# Cybersecurity Risk Assessment

import csv

# ---------------- RISK SCORING ----------------
impact_score = {"Low": 1, "Medium": 2, "High": 3}
likelihood_score = {"Low": 1, "Medium": 2, "High": 3}

# ---------------- IDENTIFIED RISKS ----------------
risks = [
    {
        "Risk ID": "R1",
        "Role": "Analyst",
        "Description": "Unnecessary access to customer data",
        "Impact": "High",
        "Likelihood": "Medium"
    },
    {
        "Risk ID": "R2",
        "Role": "Senior Analyst",
        "Description": "Excessive report modification privileges",
        "Impact": "Medium",
        "Likelihood": "Medium"
    },
    {
        "Risk ID": "R3",
        "Role": "Admin",
        "Description": "Admin account without multi-factor authentication",
        "Impact": "High",
        "Likelihood": "High"
    }
]


def calculate_risk_score(impact, likelihood):
    return impact_score[impact] * likelihood_score[likelihood]


def display_risk_register():
    print("\n========== CYBERSECURITY RISK REGISTER ==========\n")

    for risk in risks:
        score = calculate_risk_score(risk["Impact"], risk["Likelihood"])

        if score >= 6:
            level = "HIGH"
        elif score >= 3:
            level = "MEDIUM"
        else:
            level = "LOW"

        print(f"Risk ID     : {risk['Risk ID']}")
        print(f"Role        : {risk['Role']}")
        print(f"Issue       : {risk['Description']}")
        print(f"Impact      : {risk['Impact']}")
        print(f"Likelihood  : {risk['Likelihood']}")
        print(f"Risk Score  : {score}")
        print(f"Risk Level  : {level}")
        print("-" * 55)


def export_to_csv(filename="risk_register.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Risk ID", "Role", "Description", "Impact", "Likelihood", "Risk Score"])

        for risk in risks:
            score = calculate_risk_score(risk["Impact"], risk["Likelihood"])
            writer.writerow([
                risk["Risk ID"],
                risk["Role"],
                risk["Description"],
                risk["Impact"],
                risk["Likelihood"],
                score
            ])

    print(f"\n✅ Risk register exported successfully → {filename}")


# ---------------- MAIN ----------------
if __name__ == "__main__":
    display_risk_register()
    export_to_csv()
