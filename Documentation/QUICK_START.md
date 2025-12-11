# 🚀 Quick Start Guide - Stock Tracker Pro

Get your professional stock portfolio calculator up and running in 5 minutes!

## 📋 Prerequisites Checklist

Before you begin, make sure you have:
- [ ] Python 3.8+ installed ([Download here](https://www.python.org/downloads/))
- [ ] pip installed (comes with Python)
- [ ] A modern web browser (Chrome, Firefox, Safari, or Edge)
- [ ] Basic terminal/command prompt knowledge

## ⚡ 5-Minute Setup

### Step 1: Download & Extract (30 seconds)
```bash
# Download the project files
# Extract the ZIP file to a folder of your choice
cd stock-tracker-pro
```

### Step 2: Install Dependencies (2 minutes)
```bash
# Install required packages
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed Flask-3.0.0 Werkzeug-3.0.1 ...
```

### Step 3: Run the Application (30 seconds)
```bash
# Start the server
python app.py
```

**Expected output:**
```
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
Press CTRL+C to quit
```

### Step 4: Open in Browser (1 minute)
1. Open your web browser
2. Go to: **http://localhost:5000**
3. You should see the Stock Tracker Pro homepage! 🎉

## 🎯 First Use Tutorial

### Calculate Your First Portfolio

1. **Enter Stock Data**
   ```
   AAPL:10, TSLA:5, MSFT:3
   ```

2. **Click "Calculate Investment"**
   - See your total portfolio value
   - View detailed breakdown
   - Explore allocation charts

3. **Export Your Results**
   - Choose TXT, CSV, or JSON format
   - Download for your records

### Try These Sample Portfolios

**Tech Portfolio:**
```
AAPL:10, MSFT:8, GOOGL:5, NVDA:3, AMD:15
```

**Diversified Portfolio:**
```
AAPL:5, JPM:10, WMT:8, DIS:6, V:4, NFLX:3
```

**High-Value Portfolio:**
```
TSLA:20, NVDA:10, ADBE:5, CRM:8
```

## 🔧 Common Issues & Solutions

### Issue: "pip not found"
**Solution:**
```bash
# Windows
python -m ensurepip --upgrade

# macOS/Linux
python3 -m ensurepip --upgrade
```

### Issue: "Port 5000 already in use"
**Solution:**
Edit `app.py` line 183:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### Issue: "Module not found"
**Solution:**
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Issue: "Permission denied"
**Solution:**
```bash
# Use sudo (macOS/Linux)
sudo pip install -r requirements.txt

# Or use --user flag
pip install --user -r requirements.txt
```

## 📱 File Structure Overview

```
stock-tracker-pro/
├── 📄 app.py              # Main application
├── 📄 prices.py           # Stock prices
├── 📄 validators.py       # Input validation
├── 📄 exporters.py        # Export functionality
├── 📄 requirements.txt    # Dependencies
├── 📁 static/
│   ├── style.css         # Styling
│   ├── app.js            # Main JavaScript
│   └── results.js        # Results JavaScript
└── 📁 templates/
    ├── base.html         # Base template
    ├── index.html        # Home page
    ├── result.html       # Results page
    ├── 404.html          # Error page
    └── 500.html          # Error page
```

## 🎨 Features at a Glance

### Input Methods
- ✅ Type manually: `AAPL:10, TSLA:5`
- ✅ Click stock cards to add
- ✅ Load sample data
- ✅ Real-time validation

### Stock Browser
- 🔍 Search by symbol or name
- 🏷️ Filter by sector
- ➕ Quick-add buttons
- 📊 25+ stocks available

### Results Display
- 📋 **Breakdown Tab**: Detailed table
- 🥧 **Allocation Tab**: Visual pie chart
- 📈 **Analysis Tab**: Statistics & metrics

### Export Options
- 📄 Plain Text (TXT)
- 📊 Spreadsheet (CSV)
- 🔧 JSON Data
- 🖨️ Print-friendly format

## 🎓 Tips for Best Experience

### Performance Tips
1. Use a modern browser (Chrome recommended)
2. Enable JavaScript for full features
3. Keep browser cache enabled
4. Use Wi-Fi for faster loading

### Input Tips
1. Separate stocks with commas or spaces
2. Use decimal quantities: `AAPL:2.5`
3. Capital or lowercase symbols work: `aapl` = `AAPL`
4. Mix separators: `AAPL:10 TSLA:5,MSFT:3`

### Workflow Tips
1. Save common portfolios as TXT files
2. Use CSV export for Excel analysis
3. Use JSON for programmatic access
4. Bookmark your favorite view

## 🔌 API Quick Reference

### Get All Stocks
```bash
curl http://localhost:5000/api/stocks
```

### Get Stock Price
```bash
curl http://localhost:5000/api/price/AAPL
```

### Calculate Portfolio (POST)
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"stocks": "AAPL:10, TSLA:5"}'
```

## 🎯 Next Steps

Now that you're up and running:

1. ✅ **Explore the Features**
   - Try different stock combinations
   - Experiment with the filters
   - Check out the analysis tab

2. ✅ **Customize Your Experience**
   - Add your favorite stocks to `prices.py`
   - Adjust colors in `style.css`
   - Modify validation rules in `validators.py`

3. ✅ **Learn the API**
   - Read API documentation in README.md
   - Test endpoints with curl or Postman
   - Build your own integrations

4. ✅ **Deploy to Production**
   - Follow deployment guide in README.md
   - Choose your hosting platform
   - Configure environment variables

## 📞 Need Help?

- 📖 Full documentation: See **README.md**
- 🐛 Report issues: Create GitHub issue
- 💬 Questions: Email support team
- 🌟 Share feedback: Rate on GitHub

## 🎉 You're All Set!

Congratulations! Your Stock Tracker Pro is now running. Start calculating your investment portfolio and enjoy the professional experience!

---

**Happy Tracking! 📈💰**