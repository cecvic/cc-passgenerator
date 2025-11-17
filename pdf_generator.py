"""
Entry Pass PDF Generator
Generates personalized entry passes for National One Health Mission Assembly 2025
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import qrcode
from PIL import Image
import io
import random
import string


class EntryPassGenerator:
    """Generates entry pass PDFs for event registrants"""

    def __init__(self):
        self.page_width, self.page_height = letter
        self.margin = 0.5 * inch

    def generate_registration_id(self, length=6):
        """Generate a unique registration ID"""
        characters = string.ascii_letters + string.digits
        return ''.join(random.choices(characters, k=length))

    def create_qr_code(self, data, size=150):
        """Create a QR code image"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        # Convert to bytes
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)

        return ImageReader(img_byte_arr)

    def draw_border_decoration(self, c):
        """Draw decorative border elements"""
        # Draw corner diamonds
        c.setFillColor(colors.HexColor('#4169E1'))  # Royal blue

        # Top-left corner diamond
        c.circle(50, self.page_height - 50, 8, fill=1)

        # Top-right corner diamond
        c.circle(self.page_width - 50, self.page_height - 50, 8, fill=1)

        # Bottom-left corner diamond
        c.circle(50, 50, 8, fill=1)

        # Bottom-right corner diamond
        c.circle(self.page_width - 50, 50, 8, fill=1)

        # Draw gold/brown decorative lines
        c.setStrokeColor(colors.HexColor('#B8860B'))  # Dark goldenrod
        c.setLineWidth(2)

        # Top border
        c.line(70, self.page_height - 50, self.page_width - 70, self.page_height - 50)

        # Bottom border
        c.line(70, 50, self.page_width - 70, 50)

        # Left border
        c.line(50, 70, 50, self.page_height - 70)

        # Right border
        c.line(self.page_width - 50, 70, self.page_width - 50, self.page_height - 70)

        # Additional decorative horizontal lines
        c.setStrokeColor(colors.HexColor('#DAA520'))  # Goldenrod
        c.setLineWidth(1)

        # Bottom orange/gold bar
        c.setFillColor(colors.HexColor('#FFA500'))
        c.rect(70, 35, self.page_width - 140, 5, fill=1, stroke=0)

    def generate_pass(self, name, designation, organization, email, output_path):
        """
        Generate an entry pass PDF

        Args:
            name: Full name of the registrant
            designation: Job designation
            organization: Ministry/Department/Organization
            email: Email address for QR code
            output_path: Path to save the PDF
        """
        c = canvas.Canvas(output_path, pagesize=letter)

        # Generate unique registration ID
        reg_id = self.generate_registration_id()

        # Draw decorative borders
        self.draw_border_decoration(c)

        # Event title
        c.setFont("Helvetica-Bold", 24)
        c.setFillColor(colors.black)
        title = "National One Health Mission"
        title_width = c.stringWidth(title, "Helvetica-Bold", 24)
        c.drawString((self.page_width - title_width) / 2, self.page_height - 140, title)

        c.setFont("Helvetica-Bold", 24)
        subtitle = "Assembly 2025"
        subtitle_width = c.stringWidth(subtitle, "Helvetica-Bold", 24)
        c.drawString((self.page_width - subtitle_width) / 2, self.page_height - 170, subtitle)

        # Name (in red)
        c.setFont("Helvetica-Bold", 28)
        c.setFillColor(colors.HexColor('#DC143C'))  # Crimson red
        name_width = c.stringWidth(name, "Helvetica-Bold", 28)
        c.drawString((self.page_width - name_width) / 2, self.page_height - 230, name)

        # Name verification text
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.black)
        verify_text = "(Name to be verified as per valid Government ID Proof)"
        verify_width = c.stringWidth(verify_text, "Helvetica", 10)
        c.drawString((self.page_width - verify_width) / 2, self.page_height - 250, verify_text)

        # Designation (in red)
        c.setFont("Helvetica-Bold", 22)
        c.setFillColor(colors.HexColor('#DC143C'))
        desig_width = c.stringWidth(designation, "Helvetica-Bold", 22)
        c.drawString((self.page_width - desig_width) / 2, self.page_height - 285, designation)

        # Organization (in red)
        c.setFont("Helvetica-Bold", 22)
        org_width = c.stringWidth(organization, "Helvetica-Bold", 22)
        c.drawString((self.page_width - org_width) / 2, self.page_height - 315, organization)

        # Registration ID (top left)
        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(colors.black)
        c.drawString(100, self.page_height - 100, reg_id)

        # Date (top right)
        c.setFont("Helvetica-Bold", 16)
        date_text = "20 - 21 Nov 2025"
        date_width = c.stringWidth(date_text, "Helvetica-Bold", 16)
        c.drawString(self.page_width - 100 - date_width, self.page_height - 100, date_text)

        # QR Codes
        location_qr_data = "https://maps.google.com/?q=Event+Location+Gate+07"
        agenda_qr_data = "https://event.gov.in/agenda"

        location_qr = self.create_qr_code(location_qr_data)
        agenda_qr = self.create_qr_code(agenda_qr_data)

        # Left QR code (Location)
        c.drawImage(location_qr, 80, 180, width=100, height=100)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(85, 160, "Scan here for location")
        c.setFont("Helvetica-Bold", 11)
        c.drawString(85, 145, "Entrance: Gate 07")

        # Right QR code (Agenda)
        c.drawImage(agenda_qr, self.page_width - 180, 180, width=100, height=100)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(self.page_width - 175, 160, "Scan here for")
        c.drawString(self.page_width - 175, 145, "Agenda and Program")

        # Footer disclaimer text
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.black)
        disclaimer = "This entry pass is strictly non-transferable and valid during the period of"
        disclaimer2 = "One Health Conclave 2025 only. Sharing, duplicating, or attempting to"
        disclaimer3 = "reuse this pass is strictly prohibited and may lead to denial of entry due to"
        disclaimer4 = "security protocols"

        disclaimer_width = c.stringWidth(disclaimer, "Helvetica", 9)
        disclaimer2_width = c.stringWidth(disclaimer2, "Helvetica", 9)
        disclaimer3_width = c.stringWidth(disclaimer3, "Helvetica", 9)
        disclaimer4_width = c.stringWidth(disclaimer4, "Helvetica", 9)

        c.drawString((self.page_width - disclaimer_width) / 2, 120, disclaimer)
        c.drawString((self.page_width - disclaimer2_width) / 2, 108, disclaimer2)
        c.drawString((self.page_width - disclaimer3_width) / 2, 96, disclaimer3)
        c.drawString((self.page_width - disclaimer4_width) / 2, 84, disclaimer4)

        # Save the PDF
        c.save()

        return reg_id


# Example usage
if __name__ == "__main__":
    generator = EntryPassGenerator()
    reg_id = generator.generate_pass(
        name="Gaurav",
        designation="Manager",
        organization="ICMR",
        email="gaurav@icmr.gov.in",
        output_path="test_pass.pdf"
    )
    print(f"Generated test pass with registration ID: {reg_id}")
