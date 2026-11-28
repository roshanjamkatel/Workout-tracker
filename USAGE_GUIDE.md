# 🏋️ Workout Tracker - Complete Usage Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Authentication](#authentication)
3. [Dashboard](#dashboard)
4. [Logging Workouts](#logging-workouts)
5. [Tracking Progress](#tracking-progress)
6. [Managing Workout Plans](#managing-workout-plans)
7. [The 21-Week Program](#the-21-week-program)
8. [Tips & Best Practices](#tips--best-practices)

---

## Getting Started

### Installation & Setup

1. **Install Python 3.10+**
   ```bash
   python --version  # Should show 3.10 or higher
   ```

2. **Clone the Repository**
   ```bash
   git clone https://github.com/roshanjamkatel/Workout-tracker.git
   cd Workout-tracker
   ```

3. **Install Dependencies**
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh  # Install uv if needed
   uv sync
   ```

4. **Run the App**
   ```bash
   uv run streamlit run streamlit_app.py
   ```

5. **Access in Browser**
   - Open `http://localhost:8501`
   - Use demo credentials to log in

---

## Authentication

### Demo Login (Development)

The app runs in demo mode by default for easy testing.

**Demo Users Available:**
- `demo_user@example.com` - Pre-configured demo account
- `john.doe@example.com` - Another example account
- Create custom account with any email

### For Production (Apple OAuth)

To set up real Apple Sign-In:

1. Register your app with Apple Developer
2. Configure OAuth credentials
3. Set `DEMO_MODE=false` in environment variables
4. Deploy with proper HTTPS

---

## Dashboard

The dashboard is your home screen showing:

### 📊 Key Metrics
- **Active Plan** - Your currently selected workout plan
- **Total Workouts** - Lifetime workout count
- **This Week** - Workouts logged in current week

### 📝 Recent Workouts
- Last 10 workouts logged
- Shows exercise, sets, reps, weight, and date
- Quick reference for consistency

### 📈 Quick Stats
- **Unique Exercises** - How many different exercises you've logged
- **Total Sets** - Cumulative sets across all workouts
- **Average Weight** - Mean weight across all exercises

---

## Logging Workouts

### How to Log a Workout

1. Click **"🏋️ Log Workout"** in the sidebar
2. Fill in the exercise details:

#### Required Fields
- **Exercise Name** (e.g., "Barbell Bench Press")
- **Date** (defaults to today)

#### Optional but Important
- **Sets** - Number of sets performed (default: 3)
- **Reps** - Repetitions per set (default: 10)
- **Weight** - Weight used in pounds (optional but recommended)
- **Rest Time** - Recovery between sets
- **Notes** - Any observations (form, difficulty, RPE, etc.)

### Tips for Logging
✅ **Be Consistent** - Log every workout for accurate tracking
✅ **Use Descriptive Names** - "Barbell Bench Press" vs just "Bench"
✅ **Record Weight** - Track weight for progressive overload
✅ **Add Notes** - Track how exercises feel, RPE (Rate of Perceived Exertion)
✅ **Log Immediately** - Don't rely on memory later

### Example Log Entry
```
Exercise: Barbell Back Squat
Date: 2026-11-28
Sets: 4
Reps: 6
Weight: 315 lbs
Rest: 2:30 min
Notes: Good depth, felt strong. Slight knee pain - check form next time
```

---

## Tracking Progress

### 📊 Three Tracking Views

#### 1. Exercise Progress
**View weight and volume trends for specific exercises**

- Select any exercise you've logged
- **Weight Chart** - See your progression (is weight going up?)
- **Volume Chart** - Sets × Reps (are you doing more work?)
- **Statistics:**
  - Max Weight - Your personal record for this lift
  - Average Weight - Mean of all sessions
  - Total Volume - Cumulative sets × reps
  - Sessions - How many times you've done this exercise

**Example:**
If you logged Bench Press:
- Week 1: 185 lbs × 3 sets × 8 reps
- Week 2: 190 lbs × 3 sets × 8 reps
- Week 3: 190 lbs × 4 sets × 8 reps

You'd see the weight went up slightly, but volume increased significantly!

#### 2. Body Metrics
**Track overall body composition changes**

Metric Types:
- **Weight** - Track body weight changes (useful for surplus/deficit)
- **Body Fat %** - Monitor composition changes
- **Measurements** - Biceps, chest, waist, etc.

**How to Log:**
1. Select metric type
2. Enter value
3. Add date and notes
4. Submit

**Charts Show:**
- Trend over time
- When changes occurred
- Correlation with training phases

#### 3. Statistics
**High-level overview of your training**

Shows:
- Total workouts (all time)
- Unique exercises logged
- Total sets performed
- Average weight across exercises
- **Workout Frequency Chart** - Workouts per week
- **Top 10 Exercises** - Most logged exercises

**Use This To:**
- Identify gaps in training
- See if you're doing enough volume
- Find your favorite exercises
- Adjust if frequency drops

---

## Managing Workout Plans

### Available Plans

#### 🔥 21-Week Upper/Lower Split - Muscle Building
- **Duration:** 21 weeks
- **Frequency:** 4 days per week
- **Goal:** Maximum muscle growth (hypertrophy)
- **Focus:** Caloric surplus recommended

**Phases:**
1. **Weeks 1-7** - Foundation & Strength Base
2. **Weeks 8-14** - Progressive Overload
3. **Weeks 15-21** - Peak Hypertrophy & Deload

**Weekly Split:**
- Day 1: Upper Body A (Chest/Back)
- Day 2: Lower Body A (Quads/Glutes)
- Day 3: Rest/Mobility
- Day 4: Upper Body B (Shoulders/Arms)
- Day 5: Lower Body B (Posterior Chain)
- Days 6-7: Rest

#### 👨‍🎓 12-Week Beginner Full-Body Program
- **Duration:** 12 weeks
- **Frequency:** 3 days per week
- **Goal:** Build foundation and learn form
- **Perfect For:** Complete beginners

**Weekly Split:**
- Day 1: Full Body A
- Day 2: Full Body B
- Day 3: Full Body C

### How to Select a Plan

1. Navigate to **"📋 Manage Plans"** tab
2. Click **"Select a Plan"** tab
3. Click **"Select Plan"** button on your chosen plan
4. Plan becomes your active plan immediately
5. Can now log workouts associated with that plan

### Managing Your Plans

**View Your Plans:**
1. Go to **"Manage Plans"** > **"My Plans"** tab
2. See all plans you've selected
3. ✅ marks indicate active plan

**Switch Between Plans:**
- Click "Activate" on any saved plan
- Previous plan becomes inactive
- All future logs associate with new plan

**View Plan Details:**
- Click "View Details" to see full plan structure
- See all exercises, sets, reps, and phases

---

## The 21-Week Program

### Program Philosophy

This is a **science-backed hypertrophy program** combining:
- **Compound movements** for strength foundation
- **Progressive overload** to drive growth
- **Volume progression** across 3 phases
- **Strategic deload** for recovery

### Phase 1: Foundation (Weeks 1-7)

**Goals:**
- Establish proper form
- Build work capacity
- Establish baseline strength

**Progression:**
- Focus on form and controlled reps
- Gradually increase weight each session
- Rest 2-3 minutes on heavy compounds

**Sample Session (Day 1 - Upper A):**
```
1. Barbell Bench Press: 3×6-8
2. Chest-Supported Row: 3×8-10
3. Overhead DB Press: 3×8-10
4. Lat Pulldown: 3×8-12
5. Tri Pushdowns + DB Curls (superset): 3×10-12 each
```

### Phase 2: Progressive Overload (Weeks 8-14)

**Goals:**
- Increase training volume
- Build hypertrophy
- Develop work capacity

**Progression:**
- Increase sets from 3 to 4 on main lifts
- Add 1-2 assistance exercises per session
- Increase weight 5-10 lbs if possible

**What Changes:**
- Bench Press: 3→4 sets
- Rows: 3→4 sets
- Added exercises for variety

### Phase 3: Peak Hypertrophy (Weeks 15-20)

**Goals:**
- Maximize muscle engagement
- Hit peak volume
- Build massive muscle

**Progression:**
- 4 sets on most exercises
- 2-3 isolation exercises per session
- Slight reduction in heavy weight percentage
- More hypertrophy range (8-15 reps)

**Week 21: Deload**
- Reduce volume by 50%
- Same exercises, fewer sets
- Recovery week
- Reset for next cycle

### Nutrition Guidelines

#### Caloric Requirements
- **Surplus:** 250-500 calories above maintenance
- **Example:** 3000 cal maintenance = 3250-3500 calories
- **Tracking:** Use app or MyFitnessPal to track

#### Macronutrient Targets
| Macro | Target | Example (200 lb) |
|-------|--------|-----------------|
| Protein | 0.8-1g/lb | 160-200g |
| Carbs | Flexible* | 250-350g |
| Fats | 0.3-0.4g/lb | 60-80g |

*Adjust carbs based on:
- Energy levels in workouts
- Digestion comfort
- Body composition progress

#### Meal Frequency
- **Recommended:** 4-5 meals per day
- **Protein per meal:** 25-40g
- **Timing:** Carbs around workouts

#### Meal Example
```
Meal 1 (Breakfast): 3 whole eggs + 2 toast + banana (40g protein)
Meal 2 (Snack): Greek yogurt + granola (25g protein)
Meal 3 (Pre-Workout): Chicken + rice (45g protein)
Meal 4 (Post-Workout): Protein shake + fruit (35g protein)
Meal 5 (Dinner): Beef + potatoes + broccoli (50g protein)
```

### Supplementation

#### Essential
- **Creatine Monohydrate:** 5g daily (improves strength & muscle)
- **Whey Protein:** 1-2 scoops as needed (convenient protein source)

#### Beneficial
- **Multivitamin:** 1 daily (insurance policy)
- **Omega-3:** 2-3g daily (joint health, recovery)
- **Vitamin D3:** 2000-4000 IU daily (many deficient)

#### Optional
- **Beta-Alanine:** 3-5g daily (endurance in high reps)
- **Caffeine:** 200-400mg pre-workout (focus, strength)

### Recovery Tips

#### Sleep
- **Target:** 7-9 hours per night
- **Benefits:** Muscle growth, hormone production, recovery
- **Tips:** Consistent schedule, cool/dark room

#### Foam Rolling
- **Daily:** 2-3 minutes per muscle group
- **Target:** Quads, hamstrings, glutes, chest, back
- **Benefit:** Reduce soreness, improve mobility

#### Stretching
- **Post-Workout:** 5-10 minutes
- **Target:** Muscles trained that day
- **Hold:** 30 seconds per stretch

#### Activity on Rest Days
- Light walk (20-30 min)
- Yoga or mobility work
- Foam rolling
- **Keep HR low** - don't do intense cardio

#### Deload Week (Every 4-6 weeks)
- Reduce volume by 40-50%
- Maintain intensity (weight)
- More frequent rest days
- **Purpose:** Recovery, CNS adaptation

---

## Tips & Best Practices

### Logging Tips
✅ Log immediately after workout
✅ Be specific with exercise names
✅ Record weight used
✅ Note how exercises felt
✅ Mention any pain or discomfort

### Consistency
✅ Stick to the plan 100%
✅ Training days should be consistent
✅ Nutrition should be consistent
✅ Sleep should be consistent

### Progressive Overload
✅ Increase weight by 5 lbs when you hit target reps
✅ If can't increase weight, add reps
✅ If can't add reps, add sets
✅ Track metrics - this is KEY

### Spotting Issues
Watch for:
- 🔴 Volume decreasing week-to-week
- 🔴 Consistently unable to hit target reps
- 🔴 Excessive soreness (DOMS)
- 🔴 Plateau lasting 2+ weeks

**Solutions:**
- Review form with video
- Take a deload week
- Increase calories (more energy)
- Sleep more
- Reduce stress

### Expected Results

**4 Weeks:**
- Increased strength
- Better form
- Familiar with exercises
- 3-5 lb body weight increase

**8 Weeks:**
- Visible muscle growth
- Significant strength gains
- 5-8 lb body weight increase
- Improved work capacity

**12 Weeks:**
- Noticeable visual changes
- Major strength improvements
- 8-12 lb body weight increase
- Clothes fit differently

**21 Weeks:**
- Substantial muscle gain
- Complete body transformation
- 15-25 lb body weight increase
- Significant strength increases

---

## Troubleshooting

### "My data isn't saving"
- Database file is `workout_data.db` in app directory
- Ensure app has write permissions
- Restart the app

### "Charts aren't showing"
- Need at least one workout logged
- Try refreshing the page (Ctrl+R)
- Check browser console for errors

### "Can't select a plan"
- Database might be corrupted
- Delete `workout_data.db` (warning: loses data!)
- Restart app and select plan again

### "Login not working"
- Clear browser cookies
- Try incognito/private window
- Restart app

---

## Need Help?

- 📖 Review this guide
- 🐛 Check the troubleshooting section
- 📧 Open an issue on GitHub
- 💬 Check documentation in README.md

---

**Last Updated:** November 2026
**Version:** 1.0.0

Happy Training! 💪
