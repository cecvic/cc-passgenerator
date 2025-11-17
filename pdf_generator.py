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
from PIL import Image, ImageDraw
import io
import random
import string


class EntryPassGenerator:
    """Generates entry pass PDFs for event registrants"""

    def __init__(self):
        # Landscape orientation: swap width and height
        self.page_height, self.page_width = letter  # Portrait dimensions
        self.page_width, self.page_height = self.page_height, self.page_width  # Swap for landscape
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

    def create_logo_image(self, size=120):
        """Create the circular logo with One Health Mission design"""
        # Create a circular image
        logo_img = Image.new('RGB', (size, size), color='white')
        draw = ImageDraw.Draw(logo_img)
        
        # Draw circular border
        border_color = (65, 105, 225)  # Royal blue
        center = size // 2
        radius = size // 2 - 10
        
        # Draw outer circle
        draw.ellipse([center - radius, center - radius, center + radius, center + radius], 
                    outline=border_color, width=3)
        
        # Draw inner circle
        inner_radius = radius - 8
        draw.ellipse([center - inner_radius, center - inner_radius, 
                     center + inner_radius, center + inner_radius], 
                    outline=border_color, width=2)
        
        # Draw stylized tree/symbols (simplified representation)
        # Tree trunk
        trunk_width = 8
        trunk_height = 30
        trunk_x = center - trunk_width // 2
        trunk_y = center + 10
        draw.rectangle([trunk_x, trunk_y, trunk_x + trunk_width, trunk_y + trunk_height], 
                      fill=(139, 69, 19))  # Brown
        
        # Human symbol (circle)
        human_x = center - 25
        human_y = center - 20
        draw.ellipse([human_x - 8, human_y - 8, human_x + 8, human_y + 8], 
                    fill=(72, 209, 204))  # Light blue/teal
        
        # Animal symbol (circle)
        animal_x = center
        animal_y = center - 25
        draw.ellipse([animal_x - 8, animal_y - 8, animal_x + 8, animal_y + 8], 
                    fill=(138, 43, 226))  # Purple
        
        # Plant symbol (circle)
        plant_x = center + 25
        plant_y = center - 20
        draw.ellipse([plant_x - 8, plant_y - 8, plant_x + 8, plant_y + 8], 
                    fill=(64, 224, 208))  # Teal
        
        # Convert to bytes
        img_byte_arr = io.BytesIO()
        logo_img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        return ImageReader(img_byte_arr)

    def draw_border_decoration(self, c):
        """Draw decorative border elements matching the design"""
        # Blue diamonds at corners
        c.setFillColor(colors.HexColor('#4169E1'))  # Royal blue
        
        diamond_size = 12
        
        # Top-left corner diamond
        self.draw_diamond(c, 50, self.page_height - 50, diamond_size)
        
        # Top-right corner diamond
        self.draw_diamond(c, self.page_width - 50, self.page_height - 50, diamond_size)
        
        # Bottom-left corner diamond
        self.draw_diamond(c, 50, 50, diamond_size)
        
        # Bottom-right corner diamond
        self.draw_diamond(c, self.page_width - 50, 50, diamond_size)
        
        # Gold diamond at top center
        c.setFillColor(colors.HexColor('#DAA520'))  # Goldenrod
        self.draw_diamond(c, self.page_width / 2, self.page_height - 50, diamond_size)
        
        # Gold horizontal decorative line at top
        c.setStrokeColor(colors.HexColor('#DAA520'))  # Goldenrod
        c.setLineWidth(2)
        line_y = self.page_height - 50
        c.line(70, line_y, self.page_width - 70, line_y)
        
        # Gold horizontal decorative line at bottom
        c.line(70, 50, self.page_width - 70, 50)
        
        # Vertical borders
        c.setStrokeColor(colors.HexColor('#4169E1'))  # Royal blue
        c.setLineWidth(2)
        c.line(50, 70, 50, self.page_height - 70)
        c.line(self.page_width - 50, 70, self.page_width - 50, self.page_height - 70)

    def draw_diamond(self, c, x, y, size):
        """Draw a diamond shape using a rotated square"""
        # Save the current graphics state
        c.saveState()
        # Move to center and rotate 45 degrees
        c.translate(x, y)
        c.rotate(45)
        # Draw a square (which appears as a diamond when rotated)
        c.rect(-size, -size, size * 2, size * 2, fill=1, stroke=0)
        # Restore the graphics state
        c.restoreState()

    def generate_pass(self, name, designation, organization, email, output_path):
        """
        Generate an entry pass PDF in landscape orientation

        Args:
            name: Full name of the registrant
            designation: Job designation
            organization: Ministry/Department/Organization
            email: Email address for QR code
            output_path: Path to save the PDF
        """
        # Create canvas with landscape orientation
        c = canvas.Canvas(output_path, pagesize=(self.page_width, self.page_height))

        # Generate unique registration ID
        reg_id = self.generate_registration_id()

        # Draw decorative borders
        self.draw_border_decoration(c)

        # Pass ID (top left)
        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(colors.black)
        c.drawString(70, self.page_height - 80, reg_id)

        # Event date (top right)
        c.setFont("Helvetica-Bold", 16)
        date_text = "20 - 21 Nov 2025"
        date_width = c.stringWidth(date_text, "Helvetica-Bold", 16)
        c.drawString(self.page_width - 70 - date_width, self.page_height - 80, date_text)

        # Logo (circular, centered near top)
        logo_size = 100
        logo_x = (self.page_width - logo_size) / 2
        logo_y = self.page_height - 200
        logo_img = self.create_logo_image(logo_size)
        c.drawImage(logo_img, logo_x, logo_y, width=logo_size, height=logo_size)

        # Logo text "National One Health Mission" (below logo, curved)
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor('#4169E1'))  # Royal blue
        logo_text = "National One Health Mission"
        logo_text_width = c.stringWidth(logo_text, "Helvetica-Bold", 12)
        c.drawString((self.page_width - logo_text_width) / 2, logo_y - 20, logo_text)

        # Event title (below logo)
        c.setFont("Helvetica-Bold", 24)
        c.setFillColor(colors.black)
        title = "National One Health Mission Assembly 2025"
        title_width = c.stringWidth(title, "Helvetica-Bold", 24)
        c.drawString((self.page_width - title_width) / 2, logo_y - 60, title)

        # Name (in red, centered)
        c.setFont("Helvetica-Bold", 32)
        c.setFillColor(colors.HexColor('#DC143C'))  # Crimson red
        name_width = c.stringWidth(name, "Helvetica-Bold", 32)
        name_y = logo_y - 120
        c.drawString((self.page_width - name_width) / 2, name_y, name)

        # Name verification text (below name)
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.black)
        verify_text = "(Name to be verified as per valid Government ID Proof)"
        verify_width = c.stringWidth(verify_text, "Helvetica", 10)
        c.drawString((self.page_width - verify_width) / 2, name_y - 25, verify_text)

        # Designation (in red)
        c.setFont("Helvetica-Bold", 24)
        c.setFillColor(colors.HexColor('#DC143C'))  # Crimson red
        desig_width = c.stringWidth(designation, "Helvetica-Bold", 24)
        desig_y = name_y - 60
        c.drawString((self.page_width - desig_width) / 2, desig_y, designation)

        # Organization (in red)
        c.setFont("Helvetica-Bold", 24)
        org_width = c.stringWidth(organization, "Helvetica-Bold", 24)
        org_y = desig_y - 35
        c.drawString((self.page_width - org_width) / 2, org_y, organization)

        # QR Codes (at bottom, side by side)
        location_qr_data = "https://maps.google.com/?q=Event+Location+Gate+07"
        agenda_qr_data = "https://event.gov.in/agenda"

        location_qr = self.create_qr_code(location_qr_data)
        agenda_qr = self.create_qr_code(agenda_qr_data)

        qr_size = 100
        qr_y = 200

        # Left QR code (Location)
        left_qr_x = 150
        c.drawImage(location_qr, left_qr_x, qr_y, width=qr_size, height=qr_size)
        
        # Location text below left QR code
        c.setFont("Helvetica-Bold", 11)
        c.setFillColor(colors.black)
        location_text = "Scan here for location"
        location_text_width = c.stringWidth(location_text, "Helvetica-Bold", 11)
        c.drawString(left_qr_x + (qr_size - location_text_width) / 2, qr_y - 20, location_text)
        
        gate_text = "Entrance: Gate 07"
        gate_text_width = c.stringWidth(gate_text, "Helvetica-Bold", 11)
        c.drawString(left_qr_x + (qr_size - gate_text_width) / 2, qr_y - 35, gate_text)

        # Right QR code (Agenda)
        right_qr_x = self.page_width - 150 - qr_size
        c.drawImage(agenda_qr, right_qr_x, qr_y, width=qr_size, height=qr_size)
        
        # Agenda text below right QR code
        agenda_text = "Scan here for Agenda and Program"
        agenda_text_width = c.stringWidth(agenda_text, "Helvetica-Bold", 11)
        c.drawString(right_qr_x + (qr_size - agenda_text_width) / 2, qr_y - 20, agenda_text)

        # Footer disclaimer text (centered at bottom)
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.black)
        disclaimer_lines = [
            "This entry pass is strictly non-transferable and valid during the period of",
            "One Health Conclave 2025 only. Sharing, duplicating, or attempting to",
            "reuse this pass is strictly prohibited and may lead to denial of entry due to",
            "security protocols"
        ]
        
        disclaimer_start_y = 120
        line_height = 12
        for i, line in enumerate(disclaimer_lines):
            line_width = c.stringWidth(line, "Helvetica", 9)
            c.drawString((self.page_width - line_width) / 2, 
                        disclaimer_start_y - (i * line_height), line)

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
