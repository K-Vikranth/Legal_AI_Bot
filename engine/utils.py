import json

def load_laws(dispute_type):
    file_map = {
        "payment_default": "laws/payment_default_laws.json",
        "contract_breach": "laws/contract_breach_laws.json",
        "employment_dispute": "laws/employment_laws.json",
        "ip_violation": "laws/ip_laws.json"
    }

    with open(file_map[dispute_type], "r", encoding="utf-8") as f:
        data = json.load(f)

    return [law["section"] + " - " + law["description"] for law in data]

def load_template():
    with open("templates/legal_notice_template.txt", "r", encoding="utf-8") as f:
        return f.read()

