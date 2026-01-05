

from reportlab.pdfgen import canvas 
from reportlab.lib.pagesizes import letter import os 


def create_synthetic_acord_140(output_path): 
    c = canvas.Canvas(output_path, pagesize=letter) width, height = letter 
    # --- Header Section --- 
    c.setFont("Helvetica-Bold", 16) 
    c.drawString(50, height - 50, "ACORD 140 - PROPERTY SECTION (SYNTHETIC)") 
    c.setFont("Helvetica", 10) 
    c.drawString(50, height - 70, "AGENCY: Global Shield Insurance Partners")
    c.drawString(300, height - 70, "DATE: 01/02/2026") 
    c.drawString(50, height - 85, "NAMED INSURED: TechInnovate Solutions Inc.") 
    # --- Premises Information (Phase 1) --- 
    c.setFont("Helvetica-Bold", 12) 
    c.rect(45, height - 130, 520, 20, fill=0) 
    c.drawString(50, height - 125, "PREMISES INFORMATION") 
    c.setFont("Helvetica", 10) 
    c.drawString(55, height - 145, "Premises #: 001") 
    c.drawString(150, height - 145, "Building #: 001") 
    c.drawString(55, height - 160, "Address: 123 Future Lane, Austin, TX 78701") 
    # --- Coverage Details (The Data for your Pydantic Model) --- 
    c.setFont("Helvetica-Oblique", 10) 
    c.drawString(55, height - 185, "Subject of Insurance | Amount | Coins % | Valuation | Causes of Loss | Deductible") 
    c.setFont("Helvetica", 10) 
    # Row 1: Building 
    c.drawString(55, height - 200, "Building | $1,500,000 | 80% | RC | Special | $5,000") 
    # Row 2: Contents 
    c.drawString(55, height - 215, "Business Personal Property | $500,000 | 90% | ACV | Broad | $1,000") 
    # --- Blanket Summary --- 
    c.setFont("Helvetica-Bold", 12) 
    c.drawString(50, height - 250, "BLANKET SUMMARY") 
    c.setFont("Helvetica", 10) 
    c.drawString(55, height - 265, "Blanket #1: $2,000,000 - Total Real Property Coverage") 
    # --- Remarks (Good for Chat Mode testing) --- 
    c.setFont("Helvetica-Bold", 12) 
    c.drawString(50, height - 300, "REMARKS / ADDITIONAL INFO") c.setFont("Helvetica", 10) 
    c.drawString(55, height - 315, "Note: The server room has a secondary fire suppression system installed in 2024.") 
    c.drawString(55, height - 330, "The building was renovated to include energy-efficient HVAC in Dec 2025.") 
    c.save() print(f"Success! Synthetic ACORD 140 created at: {output_path}") 
    if __name__ == "__main__": 
        # Create the directory if it doesn't exist 
        # os.makedirs("./local_storage", exist_ok=True) 
    create_synthetic_acord_140("./local_storage/default_acord_140.pdf")