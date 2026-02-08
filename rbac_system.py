# rbac_system.py
# Role-Based Access Control (RBAC) System
# Cybersecurity / Technology Risk Style Project

import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="rbac_audit.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- RBAC DATA ----------------
roles = {
    "Admin": {
        "User Database": "Full",
        "Financial Records": "Full",
        "Reports Dashboard": "Full",
        "System Configuration": "Full",
        "Audit Logs": "Full",
        "Customer Data": "Full"
    },
    "Senior Analyst": {
        "User Database": "Read",
        "Financial Records": "Read",
        "Reports Dashboard": "Full",
        "System Configuration": "No Access",
        "Audit Logs": "Read",
        "Customer Data": "Read"
    },
    "Analyst": {
        "User Database": "Read",
        "Financial Records": "No Access",
        "Reports Dashboard": "Read",
        "System Configuration": "No Access",
        "Audit Logs": "No Access",
        "Customer Data": "Read"
    },
    "End User": {
        "User Database": "No Access",
        "Financial Records": "No Access",
        "Reports Dashboard": "No Access",
        "System Configuration": "No Access",
        "Audit Logs": "No Access",
        "Customer Data": "Read"
    }
}


# ---------------- FUNCTIONS ----------------
def display_permissions():
    print("\n========== RBAC ACCESS CONTROL MATRIX ==========\n")
    for role, permissions in roles.items():
        print(f"ROLE: {role}")
        for resource, access in permissions.items():
            print(f"  - {resource:<22} : {access}")
        print("-" * 55)


def check_access(role, resource):
    if role not in roles:
        logging.warning("Invalid role access attempt")
        return "Invalid Role"

    if resource not in roles[role]:
        logging.warning("Invalid resource access attempt")
        return "Invalid Resource"

    access = roles[role][resource]
    logging.info(f"Access checked | Role: {role} | Resource: {resource} | Access: {access}")
    return access


# ---------------- MAIN ----------------
if __name__ == "__main__":
    display_permissions()

    print("\n--- ACCESS VALIDATION ---")
    user_role = input("Enter role (Admin / Senior Analyst / Analyst / End User): ")
    resource = input("Enter resource name: ")

    result = check_access(user_role, resource)

    print("\n========== ACCESS RESULT ==========")
    print(f"Role     : {user_role}")
    print(f"Resource : {resource}")
    print(f"Access   : {result}")
    print("=" * 40)
