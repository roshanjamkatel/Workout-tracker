# 🚀 Get Started Now - Workout Tracker

## Quick Start (3 steps)

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Run the App
```bash
streamlit run streamlit_app.py
```

The app will open automatically at: **http://localhost:8501**

### 3️⃣ Login with Demo Account
- **Demo Mode is ENABLED by default**
- Select a demo user from the dropdown:
  - `demo_user@example.com` → Demo User
  - `john.doe@example.com` → John Doe  
  - `custom` → Enter your own credentials
- Click **Sign In**

## ✅ What You'll See

After login, you'll access:
- 📊 **Dashboard**: Overview of your workouts and progress
- 🏋️ **Log Workout**: Record exercises, sets, reps, and weight
- 📈 **Progress**: View charts and PR tracking
- 📋 **Manage Plans**: Select or create workout plans
- ⚙️ **Settings**: User preferences

## 🏗️ Sample 21-Week Muscle Building Plan

The app includes a pre-built 4-day upper/lower split:
- **Week 1-5**: Foundation (strength + hypertrophy)
- **Week 6-14**: Hypertrophy Focus (high volume)
- **Week 15-21**: Peak & Deload (peaking + recovery)

## 📁 Project Structure

```
Workout-tracker/
├── streamlit_app.py        # Main app - run this!
├── auth.py                 # Authentication & demo login
├── database.py             # SQLite persistence
├── workout_plans.py        # 21-week plan definition
├── requirements.txt        # Dependencies (pip install)
└── workout_data.db         # Database (auto-created)
```

## 🔧 Troubleshooting

### **Port Already in Use?**
```bash
streamlit run streamlit_app.py --server.port 8502
```

### **Missing Dependencies?**
```bash
pip install -r requirements.txt --force-reinstall
```

### **Database Corrupted?**
Delete `workout_data.db` and restart - it will auto-create a fresh one:
```bash
rm workout_data.db
streamlit run streamlit_app.py
```

### **Still Spinning Wheel?**
1. Check terminal output for errors
2. Restart: `Ctrl+C` to stop, then `streamlit run streamlit_app.py`
3. Clear browser cache: `Ctrl+Shift+Delete`
4. Try a different port (see above)

## 🎯 Next Steps

1. ✅ Install & run the app
2. 📝 Log some test workouts
3. 📊 Check the dashboard for real-time stats
4. 📋 Set the 21-week plan as active
5. 📈 Track your progress over time

## 💾 Data Storage

All data is saved locally in `workout_data.db`:
- User account info (apple ID, email, name)
- Workout logs (exercises, sets, reps, weight)
- Progress metrics (body weight, measurements)
- Saved plans (custom or sample)

**Demo Mode Disclaimer**: Demo logins don't use real Apple authentication - they create local test accounts in your SQLite database.

---

**Questions?** Check [USAGE_GUIDE.md](/USAGE_GUIDE.md) for detailed documentation.
