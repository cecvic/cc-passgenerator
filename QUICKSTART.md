# Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

## Step 2: Configure Email (2 minutes)

Edit `config.py` and update these lines:

```python
EMAIL_CONFIG = {
    'sender_email': 'your-email@gmail.com',        # ← Your email
    'sender_password': 'your-app-password-here',   # ← Your App Password
}
```

### Getting Gmail App Password:
1. Go to: https://myaccount.google.com/apppasswords
2. Generate password for "Mail"
3. Copy and paste into `config.py`

## Step 3: Test Run (1 minute)

Test with first 5 registrations:

1. Edit `config.py`:
   ```python
   PROCESSING_OPTIONS = {
       'test_mode': True,
       'test_email': 'your-test@email.com',  # Your email for testing
   }
   ```

2. Run:
   ```bash
   python3 main.py
   ```

3. Check:
   - ✅ PDFs in `generated_passes/` folder
   - ✅ Email received
   - ✅ Pass looks correct

## Step 4: Full Run (1 minute setup)

If test was successful:

1. Edit `config.py`:
   ```python
   PROCESSING_OPTIONS = {
       'test_mode': False,      # Process all registrations
       'test_email': None,      # Send to actual recipients
   }
   ```

2. Run:
   ```bash
   python3 main.py
   ```

3. ☕ Take a break! Processing 2,278 registrations takes ~2 hours

## That's it! 🎉

Monitor progress in the console and check `generation_log.csv` for detailed results.

---

## Troubleshooting

**Can't authenticate?**
- Use App Password, not regular password
- Enable 2-Factor Authentication first

**No emails sending?**
- Check internet connection
- Verify SMTP settings in `config.py`
- Check Gmail sending limits (~500/day)

**Missing dependencies?**
```bash
pip install --upgrade -r requirements.txt
```

---

Need more details? See [README.md](README.md)
