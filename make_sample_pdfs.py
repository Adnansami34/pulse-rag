"""Generate synthetic medical PDFs for testing. No real patient data."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

OUT = Path("sample_pdfs")
OUT.mkdir(exist_ok=True)

REPORTS = {
    "lab_report_2026_03.pdf": [
        "CITY DIAGNOSTICS - LABORATORY REPORT",
        "Patient: Ravi K. (SYNTHETIC)   Age: 52   Sex: M",
        "Report date: 2026-03-14",
        "",
        "LAB RESULTS:",
        "HbA1c: 7.8 %  (ref < 5.7)",
        "Fasting glucose: 156 mg/dL  (ref 70-99)",
        "LDL cholesterol: 142 mg/dL  (ref < 100)",
        "Serum creatinine: 1.0 mg/dL  (ref 0.7-1.3)",
        "",
        "IMPRESSION:",
        "Poorly controlled type 2 diabetes. Elevated LDL.",
    ],
    "discharge_summary_2026_05.pdf": [
        "GENERAL HOSPITAL - DISCHARGE SUMMARY",
        "Patient: Ravi K. (SYNTHETIC)",
        "Admitted: 2026-05-02   Discharged: 2026-05-06",
        "",
        "DIAGNOSIS:",
        "Community-acquired pneumonia, right lower lobe.",
        "Type 2 diabetes mellitus.",
        "",
        "HISTORY:",
        "Fever and productive cough for 4 days. Known diabetic for 6 years.",
        "",
        "MEDICATIONS:",
        "Amoxicillin-clavulanate 625 mg three times daily for 7 days",
        "Metformin 500 mg twice daily (continued)",
        "Atorvastatin 20 mg once daily (new)",
        "",
        "ALLERGIES:",
        "Sulfa drugs (rash)",
    ],
    "lab_report_2026_09.pdf": [
        "CITY DIAGNOSTICS - LABORATORY REPORT",
        "Patient: Ravi K. (SYNTHETIC)   Age: 52   Sex: M",
        "Report date: 2026-09-20",
        "",
        "LAB RESULTS:",
        "HbA1c: 6.9 %  (ref < 5.7)",
        "Fasting glucose: 128 mg/dL  (ref 70-99)",
        "LDL cholesterol: 98 mg/dL  (ref < 100)",
        "Serum creatinine: 1.1 mg/dL  (ref 0.7-1.3)",
        "",
        "IMPRESSION:",
        "Improving glycemic control. LDL now within target.",
    ],
}

for name, lines in REPORTS.items():
    c = canvas.Canvas(str(OUT / name), pagesize=A4)
    y = 800
    for line in lines:
        c.drawString(50, y, line)
        y -= 18
        if y < 60:
            c.showPage()
            y = 800
    c.save()
    print("wrote", OUT / name)
