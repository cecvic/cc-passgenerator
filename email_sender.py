"""
Email Sender Module
Sends entry passes via email with PDF attachments
"""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
from typing import Optional
import time


class EmailSender:
    """Handles sending entry pass emails with PDF attachments"""

    def __init__(self, smtp_server: str, smtp_port: int, sender_email: str, sender_password: str):
        """
        Initialize email sender

        Args:
            smtp_server: SMTP server address (e.g., 'smtp.gmail.com')
            smtp_port: SMTP port (e.g., 587 for TLS, 465 for SSL)
            sender_email: Sender's email address
            sender_password: Sender's email password or app-specific password
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password

    def create_email_body(self, name: str, designation: str, organization: str, reg_id: str) -> str:
        """
        Create HTML email body

        Args:
            name: Registrant's name
            designation: Registrant's designation
            organization: Registrant's organization
            reg_id: Registration ID

        Returns:
            HTML formatted email body
        """
        html_body = f"""
        <html>
            <head>
                <style>
                    body {{
                        font-family: Arial, sans-serif;
                        line-height: 1.6;
                        color: #333;
                    }}
                    .header {{
                        background-color: #4169E1;
                        color: white;
                        padding: 20px;
                        text-align: center;
                        border-radius: 5px 5px 0 0;
                    }}
                    .content {{
                        padding: 20px;
                        background-color: #f9f9f9;
                    }}
                    .highlight {{
                        color: #DC143C;
                        font-weight: bold;
                    }}
                    .info-box {{
                        background-color: white;
                        padding: 15px;
                        margin: 15px 0;
                        border-left: 4px solid #4169E1;
                        border-radius: 3px;
                    }}
                    .footer {{
                        background-color: #333;
                        color: white;
                        padding: 15px;
                        text-align: center;
                        font-size: 12px;
                        border-radius: 0 0 5px 5px;
                    }}
                    .button {{
                        background-color: #4169E1;
                        color: white;
                        padding: 10px 20px;
                        text-decoration: none;
                        border-radius: 5px;
                        display: inline-block;
                        margin: 10px 0;
                    }}
                </style>
            </head>
            <body>
                <div class="header">
                    <h1>National One Health Mission Assembly 2025</h1>
                    <p>Your Entry Pass is Ready!</p>
                </div>

                <div class="content">
                    <p>Dear <strong>{name}</strong>,</p>

                    <p>Greetings from the <strong>National One Health Mission Assembly 2025</strong> organizing committee!</p>

                    <p>We are delighted to confirm your registration for the event. Your personalized entry pass has been generated and is attached to this email.</p>

                    <div class="info-box">
                        <h3>Your Registration Details:</h3>
                        <ul>
                            <li><strong>Name:</strong> {name}</li>
                            <li><strong>Designation:</strong> {designation}</li>
                            <li><strong>Organization:</strong> {organization}</li>
                            <li><strong>Registration ID:</strong> <span class="highlight">{reg_id}</span></li>
                        </ul>
                    </div>

                    <div class="info-box">
                        <h3>Event Details:</h3>
                        <ul>
                            <li><strong>Event:</strong> National One Health Mission Assembly 2025</li>
                            <li><strong>Date:</strong> 20-21 November 2025</li>
                            <li><strong>Entry Gate:</strong> Gate 07</li>
                        </ul>
                    </div>

                    <h3>Important Instructions:</h3>
                    <ul>
                        <li>📄 Please <strong>download and print</strong> the attached entry pass</li>
                        <li>🪪 Bring a <strong>valid government ID</strong> for verification at the entrance</li>
                        <li>⏰ Arrive early to avoid last-minute rush</li>
                        <li>🚫 This pass is <strong>non-transferable</strong> and valid only for the registered person</li>
                        <li>📱 You can also save a digital copy on your mobile device</li>
                        <li>🔍 Use the QR codes on your pass for location and agenda details</li>
                    </ul>

                    <p>If you have any questions or need assistance, please don't hesitate to contact us.</p>

                    <p>We look forward to welcoming you at the event!</p>

                    <p><strong>Best regards,</strong><br>
                    National One Health Mission Assembly 2025<br>
                    Organizing Committee</p>
                </div>

                <div class="footer">
                    <p>&copy; 2025 National One Health Mission Assembly. All rights reserved.</p>
                    <p>This is an automated email. Please do not reply to this message.</p>
                </div>
            </body>
        </html>
        """
        return html_body

    def send_email(self, recipient_email: str, recipient_name: str, designation: str,
                   organization: str, reg_id: str, pdf_path: str,
                   retry_count: int = 3, retry_delay: int = 2) -> bool:
        """
        Send entry pass email with PDF attachment

        Args:
            recipient_email: Recipient's email address
            recipient_name: Recipient's name
            designation: Recipient's designation
            organization: Recipient's organization
            reg_id: Registration ID
            pdf_path: Path to the PDF entry pass
            retry_count: Number of retry attempts on failure
            retry_delay: Delay between retries in seconds

        Returns:
            True if email sent successfully, False otherwise
        """
        subject = f"Your Entry Pass - National One Health Mission Assembly 2025 [ID: {reg_id}]"

        # Create message
        msg = MIMEMultipart('alternative')
        msg['From'] = self.sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject

        # Plain text version (fallback)
        plain_text = f"""
        Dear {recipient_name},

        Your entry pass for National One Health Mission Assembly 2025 is attached.

        Registration Details:
        - Name: {recipient_name}
        - Designation: {designation}
        - Organization: {organization}
        - Registration ID: {reg_id}

        Event Details:
        - Date: 20-21 November 2025
        - Entry Gate: Gate 07

        Important: Please bring a valid government ID for verification.

        Best regards,
        National One Health Mission Assembly 2025 Organizing Committee
        """

        # HTML version
        html = self.create_email_body(recipient_name, designation, organization, reg_id)

        # Attach both versions
        msg.attach(MIMEText(plain_text, 'plain'))
        msg.attach(MIMEText(html, 'html'))

        # Attach PDF
        if os.path.exists(pdf_path):
            with open(pdf_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())

            encoders.encode_base64(part)
            filename = f"EntryPass_{reg_id}_{recipient_name.replace(' ', '_')}.pdf"
            part.add_header(
                'Content-Disposition',
                f'attachment; filename= {filename}',
            )
            msg.attach(part)
        else:
            print(f"Warning: PDF file not found: {pdf_path}")
            return False

        # Send email with retry logic
        for attempt in range(retry_count):
            try:
                # Connect to SMTP server
                if self.smtp_port == 465:
                    # SSL
                    server = smtplib.SMTP_SSL(self.smtp_server, self.smtp_port)
                else:
                    # TLS
                    server = smtplib.SMTP(self.smtp_server, self.smtp_port)
                    server.starttls()

                # Login
                server.login(self.sender_email, self.sender_password)

                # Send email
                server.send_message(msg)
                server.quit()

                print(f"✓ Email sent successfully to {recipient_email}")
                return True

            except smtplib.SMTPAuthenticationError:
                print(f"✗ Authentication failed. Please check your email credentials.")
                return False

            except smtplib.SMTPException as e:
                print(f"✗ SMTP error occurred (attempt {attempt + 1}/{retry_count}): {str(e)}")
                if attempt < retry_count - 1:
                    time.sleep(retry_delay)
                    retry_delay *= 2  # Exponential backoff
                else:
                    return False

            except Exception as e:
                print(f"✗ Unexpected error (attempt {attempt + 1}/{retry_count}): {str(e)}")
                if attempt < retry_count - 1:
                    time.sleep(retry_delay)
                    retry_delay *= 2
                else:
                    return False

        return False


# Example usage
if __name__ == "__main__":
    # This is just for testing - actual credentials should be provided via config
    print("Email sender module loaded successfully")
    print("Configure SMTP settings in config.py before running the main script")
