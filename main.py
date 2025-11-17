"""
Main Entry Pass Generator Script
Orchestrates the complete workflow of generating entry passes and sending emails
"""

import pandas as pd
import os
import sys
from datetime import datetime
from tqdm import tqdm
import time

from pdf_generator import EntryPassGenerator
from email_sender import EmailSender
from config import EMAIL_CONFIG, FILE_PATHS, PROCESSING_OPTIONS, EXCEL_COLUMNS


class EntryPassProcessor:
    """Main processor for generating and sending entry passes"""

    def __init__(self):
        self.pdf_generator = EntryPassGenerator()
        self.email_sender = None
        self.log_data = []

        # Create output directory if it doesn't exist
        os.makedirs(FILE_PATHS['output_dir'], exist_ok=True)

        # Initialize email sender if email sending is enabled
        if PROCESSING_OPTIONS['send_emails']:
            self.validate_email_config()
            self.email_sender = EmailSender(
                smtp_server=EMAIL_CONFIG['smtp_server'],
                smtp_port=EMAIL_CONFIG['smtp_port'],
                sender_email=EMAIL_CONFIG['sender_email'],
                sender_password=EMAIL_CONFIG['sender_password']
            )

    def validate_email_config(self):
        """Validate email configuration before starting"""
        if EMAIL_CONFIG['sender_email'] == 'your-email@gmail.com':
            print("=" * 70)
            print("ERROR: Please update the email configuration in config.py")
            print("=" * 70)
            print("\nYou need to set:")
            print("  1. sender_email: Your email address")
            print("  2. sender_password: Your app-specific password")
            print("\nFor Gmail users:")
            print("  - Enable 2-Factor Authentication")
            print("  - Generate an App Password: https://myaccount.google.com/apppasswords")
            print("  - Use the App Password in config.py")
            print("=" * 70)
            sys.exit(1)

    def load_registration_data(self):
        """Load and clean registration data from Excel"""
        print(f"\n📊 Loading registration data from {FILE_PATHS['excel_file']}...")

        try:
            df = pd.read_excel(FILE_PATHS['excel_file'])
            print(f"✓ Loaded {len(df)} rows from Excel file")

            # Remove completely empty rows
            df = df.dropna(how='all')
            print(f"✓ After removing empty rows: {len(df)} rows")

            if PROCESSING_OPTIONS['clean_data']:
                # Remove rows with missing critical data
                critical_cols = [
                    EXCEL_COLUMNS['name'],
                    EXCEL_COLUMNS['designation'],
                    EXCEL_COLUMNS['email']
                ]

                before_clean = len(df)
                df = df.dropna(subset=critical_cols)
                print(f"✓ After cleaning missing data: {len(df)} rows (removed {before_clean - len(df)} incomplete records)")

            # Fill missing organization with "Not Specified"
            if EXCEL_COLUMNS['organization'] in df.columns:
                df[EXCEL_COLUMNS['organization']].fillna('Not Specified', inplace=True)

            # Test mode - process only first few records
            if PROCESSING_OPTIONS['test_mode']:
                print("\n⚠️  TEST MODE ENABLED - Processing only first 5 records")
                df = df.head(5)

            return df

        except FileNotFoundError:
            print(f"✗ Error: File '{FILE_PATHS['excel_file']}' not found!")
            sys.exit(1)
        except Exception as e:
            print(f"✗ Error loading Excel file: {str(e)}")
            sys.exit(1)

    def generate_pass_for_registrant(self, name, designation, organization, email, index):
        """Generate PDF pass for a single registrant"""
        # Create sanitized filename
        sanitized_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
        sanitized_name = sanitized_name.replace(' ', '_')
        pdf_filename = f"EntryPass_{index:04d}_{sanitized_name}.pdf"
        pdf_path = os.path.join(FILE_PATHS['output_dir'], pdf_filename)

        # Skip if PDF already exists and skip_existing is True
        if PROCESSING_OPTIONS['skip_existing'] and os.path.exists(pdf_path):
            print(f"  ⏭️  Skipping (already exists): {name}")
            return pdf_path, None

        try:
            # Generate PDF
            reg_id = self.pdf_generator.generate_pass(
                name=name,
                designation=designation,
                organization=organization,
                email=email,
                output_path=pdf_path
            )
            return pdf_path, reg_id
        except Exception as e:
            print(f"  ✗ Error generating PDF for {name}: {str(e)}")
            return None, None

    def send_email_for_registrant(self, email, name, designation, organization, reg_id, pdf_path):
        """Send email with PDF attachment to a single registrant"""
        # Use test email if configured
        recipient_email = PROCESSING_OPTIONS['test_email'] if PROCESSING_OPTIONS['test_email'] else email

        try:
            success = self.email_sender.send_email(
                recipient_email=recipient_email,
                recipient_name=name,
                designation=designation,
                organization=organization,
                reg_id=reg_id,
                pdf_path=pdf_path,
                retry_count=EMAIL_CONFIG['retry_count'],
                retry_delay=EMAIL_CONFIG['retry_delay']
            )
            return success
        except Exception as e:
            print(f"  ✗ Error sending email to {email}: {str(e)}")
            return False

    def process_registrations(self):
        """Main processing function"""
        print("\n" + "=" * 70)
        print("ENTRY PASS GENERATOR - National One Health Mission Assembly 2025")
        print("=" * 70)

        # Load data
        df = self.load_registration_data()

        if len(df) == 0:
            print("✗ No valid registrations found to process!")
            return

        print(f"\n📋 Processing {len(df)} registrations...")
        print(f"   - Generate PDFs: {PROCESSING_OPTIONS['generate_pdfs']}")
        print(f"   - Send Emails: {PROCESSING_OPTIONS['send_emails']}")

        if PROCESSING_OPTIONS['test_email']:
            print(f"   - Test Mode: All emails will be sent to {PROCESSING_OPTIONS['test_email']}")

        print("\n" + "=" * 70)

        # Process each registration
        success_count = 0
        fail_count = 0
        email_success_count = 0
        email_fail_count = 0

        start_time = datetime.now()

        for idx, row in tqdm(df.iterrows(), total=len(df), desc="Processing registrations"):
            name = str(row[EXCEL_COLUMNS['name']]).strip()
            designation = str(row[EXCEL_COLUMNS['designation']]).strip()
            organization = str(row[EXCEL_COLUMNS['organization']]).strip()
            email = str(row[EXCEL_COLUMNS['email']]).strip().lower()

            print(f"\n[{idx + 1}/{len(df)}] Processing: {name}")

            pdf_path = None
            reg_id = None
            pdf_status = "Skipped"
            email_status = "Skipped"

            # Generate PDF
            if PROCESSING_OPTIONS['generate_pdfs']:
                pdf_path, reg_id = self.generate_pass_for_registrant(
                    name, designation, organization, email, idx
                )

                if pdf_path and reg_id:
                    print(f"  ✓ PDF generated: {os.path.basename(pdf_path)} [ID: {reg_id}]")
                    pdf_status = "Success"
                    success_count += 1
                else:
                    print(f"  ✗ Failed to generate PDF")
                    pdf_status = "Failed"
                    fail_count += 1

            # Send email
            if PROCESSING_OPTIONS['send_emails'] and pdf_path and reg_id:
                email_sent = self.send_email_for_registrant(
                    email, name, designation, organization, reg_id, pdf_path
                )

                if email_sent:
                    email_status = "Success"
                    email_success_count += 1
                else:
                    email_status = "Failed"
                    email_fail_count += 1

            # Log the result
            self.log_data.append({
                'Index': idx,
                'Name': name,
                'Email': email,
                'Designation': designation,
                'Organization': organization,
                'Registration_ID': reg_id if reg_id else 'N/A',
                'PDF_Status': pdf_status,
                'Email_Status': email_status,
                'PDF_Path': pdf_path if pdf_path else 'N/A',
                'Timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })

            # Batch delay for emails (to avoid rate limiting)
            if PROCESSING_OPTIONS['send_emails'] and (idx + 1) % EMAIL_CONFIG['batch_size'] == 0:
                print(f"\n⏸️  Batch complete. Waiting {EMAIL_CONFIG['batch_delay']} seconds to avoid rate limiting...")
                time.sleep(EMAIL_CONFIG['batch_delay'])

        # Calculate processing time
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Save log
        self.save_log()

        # Print summary
        self.print_summary(len(df), success_count, fail_count, email_success_count, email_fail_count, duration)

    def save_log(self):
        """Save processing log to CSV"""
        if self.log_data:
            log_df = pd.DataFrame(self.log_data)
            log_path = FILE_PATHS['log_file']
            log_df.to_csv(log_path, index=False)
            print(f"\n📝 Log saved to: {log_path}")

    def print_summary(self, total, pdf_success, pdf_fail, email_success, email_fail, duration):
        """Print processing summary"""
        print("\n" + "=" * 70)
        print("PROCESSING SUMMARY")
        print("=" * 70)
        print(f"Total Registrations Processed: {total}")

        if PROCESSING_OPTIONS['generate_pdfs']:
            print(f"\nPDF Generation:")
            print(f"  ✓ Successful: {pdf_success}")
            print(f"  ✗ Failed: {pdf_fail}")
            print(f"  📁 Output Directory: {FILE_PATHS['output_dir']}")

        if PROCESSING_OPTIONS['send_emails']:
            print(f"\nEmail Sending:")
            print(f"  ✓ Successful: {email_success}")
            print(f"  ✗ Failed: {email_fail}")

        print(f"\nProcessing Time: {duration:.2f} seconds ({duration / 60:.2f} minutes)")
        print(f"Log File: {FILE_PATHS['log_file']}")
        print("=" * 70)

        if pdf_fail > 0 or email_fail > 0:
            print("\n⚠️  Some operations failed. Check the log file for details.")

        print("\n✅ Processing complete!")


def main():
    """Main entry point"""
    try:
        processor = EntryPassProcessor()
        processor.process_registrations()
    except KeyboardInterrupt:
        print("\n\n⚠️  Processing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
