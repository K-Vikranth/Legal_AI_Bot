from pathlib import Path

TEMPLATE_PATH = Path("templates/legal_notice_template.txt")

LAW_MAP = {
    "payment": "Section 420 IPC, Payment Default Laws",
    "contract": "Indian Contract Act, 1872",
    "employment": "Industrial Disputes Act, 1947",
    "ip": "Copyright Act, 1957 & Trademark Act, 1999"
}

def detect_dispute_type(text):
    text = text.lower()

    if "payment" in text or "money" in text:
        return "Payment Default", LAW_MAP["payment"]
    elif "contract" in text:
        return "Contract Breach", LAW_MAP["contract"]
    elif "employee" in text or "salary" in text:
        return "Employment Dispute", LAW_MAP["employment"]
    elif "copyright" in text or "trademark" in text:
        return "Intellectual Property Violation", LAW_MAP["ip"]
    else:
        return "Legal Dispute", "Applicable Indian Laws"

def generate_draft(data):
    template = TEMPLATE_PATH.read_text()

    dispute_type, laws = detect_dispute_type(data["dispute"])

    draft = template.format(
        party1_name=data["party1_name"],
        party1_address=data["party1_address"],
        party2_name=data["party2_name"],
        party2_address=data["party2_address"],
        dispute_type=dispute_type,
        dispute_description=data["dispute"],
        applicable_laws=laws
    )

    return draft




