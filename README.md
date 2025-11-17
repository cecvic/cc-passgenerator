# Entry Pass Generator

Automated solution for generating personalized entry passes for **National One Health Mission Assembly 2025** and sending them via email to all registrants.

## Features

- ✅ **PDF Generation**: Creates personalized entry passes with unique registration IDs
- ✅ **Email Distribution**: Automatically sends passes to registrants via email
- ✅ **Batch Processing**: Handles thousands of registrations efficiently
- ✅ **Progress Tracking**: Real-time progress bars and detailed logging
- ✅ **Error Handling**: Retry logic for failed operations
- ✅ **Rate Limiting**: Prevents email rate limiting with configurable batch delays
- ✅ **Test Mode**: Test with sample data before full deployment

## Project Structure

```
cc-passgenerator/
├── main.py                 # Main orchestration script
├── pdf_generator.py        # PDF generation module
├── email_sender.py         # Email sending module
├── config.py              # Configuration settings
├── requirements.txt        # Python dependencies
├── responses.xlsx         # Registration data (input)
├── entrypass.pdf          # Template reference
├── generated_passes/      # Output directory for PDFs (created automatically)
└── generation_log.csv     # Processing log (created after run)
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or navigate to the project directory:**
   ```bash
   cd cc-passgenerator
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Email Setup (IMPORTANT)

Before running the script, you MUST configure your email settings in `config.py`:

#### For Gmail Users:

1. **Enable 2-Factor Authentication** on your Google account
2. **Generate an App Password:**
   - Go to: https://myaccount.google.com/apppasswords
   - Select "Mail" and your device
   - Copy the 16-character password
3. **Update config.py:**
   ```python
   EMAIL_CONFIG = {
       'smtp_server': 'smtp.gmail.com',
       'smtp_port': 587,
       'sender_email': 'your-email@gmail.com',  # Your Gmail address
       'sender_password': 'xxxx xxxx xxxx xxxx',  # Your App Password
   }
   ```

#### For Other Email Providers:

**Outlook/Office 365:**
```python
'smtp_server': 'smtp.office365.com',
'smtp_port': 587,
```

**Yahoo Mail:**
```python
'smtp_server': 'smtp.mail.yahoo.com',
'smtp_port': 587,
```

### Configuration Options

Edit `config.py` to customize:

```python
PROCESSING_OPTIONS = {
    'generate_pdfs': True,      # Generate PDF passes
    'send_emails': True,        # Send emails with PDFs
    'test_mode': False,         # Process only first 5 records (for testing)
    'test_email': None,         # Send all emails to this address (for testing)
    'skip_existing': True,      # Skip generating PDFs if they already exist
    'clean_data': True,         # Remove incomplete registrations
}

EMAIL_CONFIG = {
    'batch_size': 50,           # Emails per batch
    'batch_delay': 60,          # Seconds between batches
    'retry_count': 3,           # Retry attempts for failed emails
}
```

## Usage

### Quick Start

1. **Ensure your registration data is in `responses.xlsx`**

2. **Configure email settings in `config.py`** (see Configuration section)

3. **Run the script:**
   ```bash
   python3 main.py
   ```

### Testing Before Full Run

It's recommended to test with a small sample first:

1. **Enable test mode in `config.py`:**
   ```python
   PROCESSING_OPTIONS = {
       'test_mode': True,           # Process only first 5 records
       'test_email': 'your-test@email.com',  # All emails go here
   }
   ```

2. **Run the script:**
   ```bash
   python3 main.py
   ```

3. **Check the output:**
   - PDFs in `generated_passes/` directory
   - Test email received at your test address
   - Log file: `generation_log.csv`

4. **If everything looks good, disable test mode and run full processing:**
   ```python
   PROCESSING_OPTIONS = {
       'test_mode': False,
       'test_email': None,
   }
   ```

### Generate PDFs Only (No Email)

To generate PDFs without sending emails:

```python
PROCESSING_OPTIONS = {
    'generate_pdfs': True,
    'send_emails': False,
}
```

### Send Emails for Pre-Generated PDFs

If you already have PDFs and just want to send emails:

```python
PROCESSING_OPTIONS = {
    'generate_pdfs': False,      # Skip PDF generation
    'send_emails': True,
    'skip_existing': True,       # Use existing PDFs
}
```

## Excel File Format

Your `responses.xlsx` should contain the following columns:

- **Full Name (Please enter Full Name as per a valid Government ID Proof)** - Registrant's full name
- **Designation** - Job title/position
- **Ministry/State/Industry/Department** - Organization/Department
- **Email ID** - Email address for sending the pass
- **Phone Number** - Contact number (optional)

## Output

### Generated Files

1. **PDFs**: Saved in `generated_passes/` directory
   - Format: `EntryPass_0001_John_Doe.pdf`

2. **Log File**: `generation_log.csv`
   - Tracks each registration's processing status
   - Columns: Index, Name, Email, Registration_ID, PDF_Status, Email_Status, PDF_Path, Timestamp

### Entry Pass Details

Each generated pass includes:
- Event name and dates (20-21 Nov 2025)
- Registrant's name (highlighted in red)
- Designation (highlighted in red)
- Organization (highlighted in red)
- Unique registration ID
- QR codes for location and agenda
- Entry gate information (Gate 07)
- Non-transferable disclaimer

## Troubleshooting

### Common Issues

1. **Authentication Error:**
   ```
   ✗ Authentication failed. Please check your email credentials.
   ```
   - **Solution**: Use App Password for Gmail, not your regular password

2. **File Not Found:**
   ```
   ✗ Error: File 'responses.xlsx' not found!
   ```
   - **Solution**: Ensure `responses.xlsx` is in the project directory

3. **SMTP Connection Error:**
   - **Solution**: Check your internet connection and SMTP settings

4. **Rate Limiting:**
   - **Solution**: Increase `batch_delay` in `config.py` (try 120 seconds)

### Gmail Sending Limits

- Gmail has daily sending limits (~500 emails/day for regular accounts)
- For large batches, consider using a business email service
- Or split processing across multiple days

## Performance

- **PDF Generation**: ~0.5-1 second per pass
- **Email Sending**: ~1-2 seconds per email (with retry logic)
- **Expected Time for 2,278 registrations**:
  - PDF Generation: ~30-40 minutes
  - Email Sending: ~1.5-2 hours (with batch delays)

## Logging

The script creates a detailed log file (`generation_log.csv`) with:
- Processing status for each registrant
- Registration IDs assigned
- PDF generation status
- Email sending status
- Timestamps

Review this file to identify any failures or issues.

## Security Notes

⚠️ **IMPORTANT:**
- Never commit `config.py` with real credentials to version control
- Use environment variables for production deployments
- Keep App Passwords secure
- The `.gitignore` file should include `config.py` and generated files

## Support

For issues or questions:
1. Check the log file: `generation_log.csv`
2. Review error messages in console output
3. Verify email configuration
4. Test with `test_mode: True` first

## License

This project is created for National One Health Mission Assembly 2025.

## Author

Generated for event management automation.

---

**Last Updated**: November 2025
