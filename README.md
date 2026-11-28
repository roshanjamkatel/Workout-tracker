# 💪 Workout Tracker - AI-Powered Workout Logging App

A comprehensive Streamlit-based workout tracking application with Apple authentication, persistent data storage, and pre-built 21-week muscle-building programs.

## ✨ Features

### 🔐 Authentication
- **Apple Sign-In Integration** - Secure login with Apple ID (Demo mode for development)
- **User Accounts** - Each user's data is isolated and persistent
- **Session Management** - Secure session handling with logout functionality

### 📋 Workout Logging
- **Daily Workout Logging** - Log exercises with sets, reps, weight, and notes
- **Exercise Tracking** - Track unlimited exercises with detailed information
- **Quick Reference** - See recommended exercises from your active plan

### 📈 Progress Tracking
- **Exercise Progress** - Visualize weight and volume progression for each exercise
- **Body Metrics** - Track weight, body fat %, measurements over time
- **Progress Charts** - Interactive charts showing trends and improvements
- **Statistics** - Total workouts, unique exercises, volume metrics, and more

### 📋 Workout Plans
- **21-Week Muscle Building Plan** - Science-backed upper/lower split with 3 phases:
  - Phase 1 (Weeks 1-7): Foundation & Movement Patterns
  - Phase 2 (Weeks 8-14): Progressive Overload
  - Phase 3 (Weeks 15-21): Peak Hypertrophy & Deload
- **Beginner 12-Week Program** - Full-body workouts for beginners
- **Customizable Plans** - Create and manage your own workout plans
- **Plan Selection** - Activate different plans and track with them

### 📊 Dashboard
- **Active Plan Display** - See your current workout plan at a glance
- **Quick Stats** - Total workouts, this week's activity, unique exercises
- **Recent Workouts** - View your most recent logged workouts
- **Weekly Overview** - Quick stats on this week's training

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- `uv` package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/roshanjamkatel/Workout-tracker.git
   cd Workout-tracker
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Run the app**
   ```bash
   uv run streamlit run streamlit_app.py
   ```

4. **Access the app**
   - Open your browser to `http://localhost:8501`
   - Use demo credentials to log in (in development mode)

## 📖 Usage Guide

### 🎯 First Time Setup

1. **Login** - Sign in with your Apple ID (or demo credentials in development)
2. **Select a Plan** - Choose from pre-built plans or create your own
3. **Start Logging** - Begin logging your workouts immediately

### 📝 Logging Workouts

1. Go to **"Log Workout"** tab
2. Enter exercise details:
   - Exercise name
   - Date of workout
   - Sets, reps, and weight
   - Optional notes (how it felt, form notes, etc.)
3. Click **"Log Workout"** to save

### 📊 Tracking Progress

#### Exercise Progress
- Select any exercise you've logged
- View weight progression chart
- See volume trends (sets × reps)
- Compare your personal records

#### Body Metrics
- Log weight, body fat %, or measurements
- Track trends over time
- Set fitness goals

#### Statistics
- View your overall workout statistics
- See workout frequency per week
- Identify your most-logged exercises
- Track total volume and sets

### 📋 Managing Plans

- **Select from Sample Plans** - Choose the 21-week muscle building or beginner plans
- **View Your Plans** - All plans you've selected are saved
- **Switch Plans** - Activate different plans as needed
- **View Plan Details** - See full workout details for each phase

## 🏋️ The 21-Week Muscle Building Plan

### Overview
A science-backed 4-day upper/lower split designed for hypertrophy (muscle growth).

### Phase 1: Foundation (Weeks 1-7)
- **Focus:** Build strength foundation and groove movement patterns
- **Frequency:** 4 days/week
- **Goal:** Establish consistent form and baseline strength

#### Sample Weekly Schedule
- **Day 1:** Upper Body A (Chest/Back focus)
- **Day 2:** Lower Body A (Quad/Glute focus)
- **Day 3:** Rest or Light Mobility
- **Day 4:** Upper Body B (Shoulders/Arms)
- **Day 5:** Lower Body B (Posterior Chain)
- **Days 6-7:** Rest/Active Recovery

### Phase 2: Progressive Overload (Weeks 8-14)
- **Focus:** Increase weights by 5-10 lbs or add reps
- **Progression:** Increase from 3 to 4 sets on compound lifts
- **Goal:** Build strength and muscle endurance

### Phase 3: Peak Hypertrophy & Deload (Weeks 15-21)
- **Focus:** Maximum hypertrophy with strategic recovery
- **Progression:** Add accessory exercises for increased volume
- **Week 21:** Complete deload week for recovery

### Nutrition Guidelines
- **Caloric Surplus:** 250-500 calories above maintenance
- **Protein:** 0.8-1g per lb of bodyweight
- **Carbs:** Adjust based on energy levels
- **Fats:** 0.3-0.4g per lb of bodyweight
- **Meal Frequency:** 4-5 meals per day

### Supplementation
- Creatine Monohydrate: 5g daily
- Whey Protein: 1-2 scoops post-workout
- Multivitamin: 1 daily
- Omega-3 Fish Oil: 2-3g daily
- Vitamin D3: 2,000-4,000 IU daily

### Recovery Tips
- Sleep 7-9 hours per night
- Stretch and foam roll daily
- Take deload weeks every 4-6 weeks
- Track workouts for progressive overload

## 💾 Data Storage

### Database Structure
- **SQLite Database** - Local database (workout_data.db)
- **User Data** - Encrypted per Apple ID
- **Workout Logs** - Timestamped with full exercise details
- **Progress Metrics** - Weight, body fat %, measurements
- **Workout Plans** - Saved as JSON for flexibility

### Data Privacy
- Each user's data is isolated by Apple ID
- All data stored locally (or cloud if deployed)
- Secure session management
- No data shared between users

## 🔧 Technical Stack

- **Frontend:** Streamlit
- **Database:** SQLite3
- **Charts:** Plotly
- **Data Processing:** Pandas
- **Authentication:** Apple Sign-In (Streamlit-compatible)

## 📱 Deployment

### Local Development
```bash
uv run streamlit run streamlit_app.py
```

### Streamlit Cloud Deployment
1. Push repository to GitHub
2. Connect to Streamlit Cloud
3. Configure secrets for Apple OAuth
4. Deploy!

### Environment Variables
```bash
# demo_mode=true for development (default)
# demo_mode=false for production with real Apple OAuth
DEMO_MODE=true
```

## 🐛 Troubleshooting

### "No active plan selected"
- Go to **Manage Plans** tab
- Select a sample plan to activate

### Database errors
- Delete `workout_data.db` to reset (will lose data!)
- Run `uv sync` to ensure dependencies are installed

### Charts not showing
- Ensure you have workout data logged
- Try logging a few exercises first

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 📞 Support

For issues and questions:
- Open a GitHub issue
- Check the troubleshooting section
- Review the usage guide

## 🎯 Future Enhancements

- [ ] Real Apple OAuth integration
- [ ] Mobile app version
- [ ] Advanced analytics and ML recommendations
- [ ] Social features (share workouts, friend challenges)
- [ ] Video form tracking with AI
- [ ] Integration with Apple Health
- [ ] Customizable rest period tracking
- [ ] Warm-up and cool-down tracking

## 📊 Version History

### v1.0.0 (Current)
- Initial release
- Full workout logging and tracking
- 21-week muscle building plan
- Dashboard and progress analytics
- Apple authentication (demo mode)
- Database persistence

---

**Made with 💪 for fitness enthusiasts**

