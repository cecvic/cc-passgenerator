# Setup Instructions - Entry Pass Generator

## ✅ Solution Complete!

Your complete entry pass generation and email distribution system is ready. Here's what's been built:

## 📦 What's Included

### Core Modules
1. **pdf_generator.py** - Generates personalized PDF entry passes
   - Replicates the original template design
   - Creates unique registration IDs (e.g., "87xEs9")
   - Includes QR codes for location and agenda
   - Professional styling with event branding

2. **email_sender.py** - Sends passes via email
   - Beautiful HTML email templates
   - PDF attachments
   - Retry logic for failed sends
   - Rate limiting to prevent blocking

3. **main.py** - Orchestrates the entire workflow
   - Reads Excel registration data
   - Generates PDFs for all registrants
   - Sends emails with passes
   - Progress tracking and logging

4. **config.py.example** - Configuration template
   - SMTP email settings
   - Processing options
   - Batch configuration

### Documentation
- **README.md** - Comprehensive guide
- **QUICKSTART.md** - 5-minute setup guide
- **requirements.txt** - Python dependencies

## 🚀 How to Use

### Step 1: Copy Configuration
```bash
cp config.py.example config.py
```

### Step 2: Configure Email

Edit `config.py` and update:

```python
EMAIL_CONFIG = {
    'sender_email': 'your-email@gmail.com',
    'sender_password': 'your-16-char-app-password',
}
```

**For Gmail:** You MUST use an App Password (not your regular password)
- Go to: https://myaccount.google.com/apppasswords
- Generate password for "Mail"
- Copy the 16-character password

### Step 3: Test First!

**IMPORTANT:** Always test before processing all 2,278 registrations!

Edit `config.py`:
```python
PROCESSING_OPTIONS = {
    'test_mode': True,                      # Process only 5 records
    'test_email': 'your-test@email.com',    # Your email for testing
}
```

Run the test:
```bash
python3 main.py
```

Check:
- ✅ PDFs created in `generated_passes/` folder
- ✅ Email received with pass attached
- ✅ Pass displays correctly with all information

### Step 4: Full Production Run

If test was successful, edit `config.py`:
```python
PROCESSING_OPTIONS = {
    'test_mode': False,     # Process all registrations
    'test_email': None,     # Send to actual recipients
}
```

Run the full process:
```bash
python3 main.py
```

## 📊 What Happens During Processing

1. **Loads** 2,278 registrations from responses.xlsx
2. **Cleans** data (removes incomplete records)
3. **Generates** personalized PDF for each person:
   - Unique registration ID
   - Name, designation, organization
   - QR codes for location/agenda
   - Professional entry pass design
4. **Sends** email to each registrant with:
   - HTML formatted email
   - PDF pass attached
   - Event details and instructions
5. **Logs** everything to generation_log.csv

## ⏱️ Processing Time

- **PDF Generation**: ~30-40 minutes for all passes
- **Email Sending**: ~1.5-2 hours (includes rate limiting)
- **Total**: ~2-2.5 hours for complete process

## 📋 Output Files

After running, you'll have:

1. **generated_passes/** - Folder with all PDFs
   - Format: `EntryPass_0001_John_Doe.pdf`
   - One file per registrant

2. **generation_log.csv** - Detailed log with:
   - Registration ID assigned
   - PDF generation status
   - Email sending status
   - Timestamps

## 🔍 Monitoring Progress

The script shows:
- Real-time progress bar
- Current registrant being processed
- Success/failure messages
- Final summary with statistics

## ⚠️ Important Notes

### Gmail Limits
- Gmail limits: ~500 emails/day for regular accounts
- For 2,278 emails, you may need to:
  - Use a business email service (unlimited)
  - Split across multiple days
  - Use multiple sender accounts

### Rate Limiting
- The script automatically pauses between batches
- Default: 50 emails per batch, 60-second delay
- Adjust in `config.py` if needed

### Security
- ⚠️ **NEVER** commit `config.py` with real credentials
- Use App Passwords (not regular passwords)
- The `.gitignore` file protects sensitive files

## 🛠️ Troubleshooting

### "Authentication failed"
→ Use App Password, not regular password
→ Enable 2-Factor Authentication first

### "File not found"
→ Ensure `responses.xlsx` is in the project directory

### "SMTP connection error"
→ Check internet connection
→ Verify SMTP settings in config.py

### Emails not sending
→ Check Gmail sending limits
→ Increase `batch_delay` to 120 seconds

## 📞 Need Help?

1. Check **QUICKSTART.md** for quick setup
2. Read **README.md** for detailed documentation
3. Review **generation_log.csv** for error details
4. Look at console output for specific errors

## 🎯 Production Checklist

Before full run, verify:
- [ ] Test mode works correctly
- [ ] Email received successfully
- [ ] PDF displays all information correctly
- [ ] Email credentials are correct (App Password)
- [ ] `responses.xlsx` has all registrations
- [ ] Have 2-3 hours for processing
- [ ] Understand Gmail sending limits

## ✨ Features Included

✅ Personalized PDF generation
✅ Unique registration IDs
✅ QR codes for location/agenda
✅ Professional email templates
✅ Batch processing with progress bars
✅ Error handling and retry logic
✅ Comprehensive logging
✅ Test mode for validation
✅ Rate limiting protection
✅ Clean data validation

---

**Ready to generate 2,278 entry passes!** 🎉

Start with test mode, then run the full process. Good luck with your event!
