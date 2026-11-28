"""Sample workout plans for the app."""

# 21-Week Upper/Lower Split for Muscle Building
MUSCLE_BUILDING_21_WEEK_PLAN = {
    "name": "21-Week Upper/Lower Split - Muscle Building",
    "description": "A science-backed 4-day upper/lower split designed for hypertrophy (muscle growth) with a 21-week progression plan. Caloric surplus recommended.",
    "duration_weeks": 21,
    "weeks": {
        "weeks_1_7": {
            "name": "Phase 1: Foundation (Weeks 1-7)",
            "focus": "Build strength foundation and groove movement patterns",
            "progression": "Focus on form and consistent reps",
            "days": {
                "day_1": {
                    "name": "Upper Body A - Strength & Chest/Back Focus",
                    "exercises": [
                        {
                            "name": "Barbell or Dumbbell Bench Press",
                            "sets": 3,
                            "reps": "6-8",
                            "notes": "Primary chest builder. Use heavier weight here.",
                            "rest": "2-3 min",
                        },
                        {
                            "name": "Chest-Supported Row or Cable Row",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Back thickness. Match the bench press intensity.",
                            "rest": "2 min",
                        },
                        {
                            "name": "Overhead Dumbbell Press",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Shoulder strength and size.",
                            "rest": "2 min",
                        },
                        {
                            "name": "Lat Pulldown or Assisted Pull-Ups",
                            "sets": 3,
                            "reps": "8-12",
                            "notes": "Back width. Adjust weight to maintain form.",
                            "rest": "90 sec",
                        },
                        {
                            "name": "Tricep Rope Pushdowns + Dumbbell Curls (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                            "notes": "Arm finisher. Minimal rest between exercises.",
                            "rest": "60-90 sec",
                        },
                    ],
                },
                "day_2": {
                    "name": "Lower Body A - Quad & Glute Focus",
                    "exercises": [
                        {
                            "name": "Barbell Back Squat or Hack Squat",
                            "sets": 3,
                            "reps": "6-8",
                            "notes": "Primary leg builder. Full depth, controlled descent.",
                            "rest": "2-3 min",
                        },
                        {
                            "name": "Romanian Deadlift (RDL)",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Hamstring and glute strength. Feel the stretch.",
                            "rest": "2 min",
                        },
                        {
                            "name": "Leg Press",
                            "sets": 3,
                            "reps": "10-12",
                            "notes": "Quad hypertrophy. Full range of motion.",
                            "rest": "90 sec",
                        },
                        {
                            "name": "Seated or Lying Leg Curl",
                            "sets": 3,
                            "reps": "10-12",
                            "notes": "Hamstring isolation. Squeeze at the top.",
                            "rest": "90 sec",
                        },
                        {
                            "name": "Standing Calf Raises",
                            "sets": 3,
                            "reps": "10-15",
                            "notes": "Calf strength. Full range from bottom to top.",
                            "rest": "60 sec",
                        },
                    ],
                },
                "day_3": {
                    "name": "Rest or Light Mobility",
                    "exercises": [
                        {
                            "name": "Active Recovery",
                            "sets": 1,
                            "reps": "20-30 min",
                            "notes": "Light walk, yoga, or mobility work. Keep heart rate low.",
                        }
                    ],
                },
                "day_4": {
                    "name": "Upper Body B - Hypertrophy & Shoulders/Arms",
                    "exercises": [
                        {
                            "name": "Incline Dumbbell Press",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Upper chest and anterior shoulders.",
                            "rest": "2 min",
                        },
                        {
                            "name": "Single-Arm Dumbbell Row",
                            "sets": 3,
                            "reps": "8-12 per side",
                            "notes": "Unilateral back work. Builds symmetry.",
                            "rest": "90 sec",
                        },
                        {
                            "name": "Cable Lateral Raises",
                            "sets": 3,
                            "reps": "12-15",
                            "notes": "Shoulder width. Use controlled tempo.",
                            "rest": "60 sec",
                        },
                        {
                            "name": "Face Pulls or Rear Delt Flys",
                            "sets": 3,
                            "reps": "12-15",
                            "notes": "Rear delts and shoulder health.",
                            "rest": "60 sec",
                        },
                        {
                            "name": "Incline Dumbbell Curls + Overhead Tricep Extension (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                            "notes": "Arm hypertrophy. Keep constant tension.",
                            "rest": "60-90 sec",
                        },
                    ],
                },
                "day_5": {
                    "name": "Lower Body B - Posterior Chain & Unilateral",
                    "exercises": [
                        {
                            "name": "Trap Bar Deadlift or Hip Thrust",
                            "sets": 3,
                            "reps": "6-10",
                            "notes": "Hip extensors. Great for glute and hamstring development.",
                            "rest": "2-3 min",
                        },
                        {
                            "name": "Bulgarian Split Squats or Walking Lunges",
                            "sets": 3,
                            "reps": "8-10 per leg",
                            "notes": "Unilateral leg work. Addresses imbalances.",
                            "rest": "90 sec",
                        },
                        {
                            "name": "Leg Extension",
                            "sets": 3,
                            "reps": "10-15",
                            "notes": "Quad isolation. Easy on knees, squeeze the contraction.",
                            "rest": "60 sec",
                        },
                        {
                            "name": "Hanging Leg Raises or Cable Crunches",
                            "sets": 3,
                            "reps": "10-15",
                            "notes": "Core and abs. Controlled movement.",
                            "rest": "60 sec",
                        },
                    ],
                },
                "day_6_7": {
                    "name": "Rest / Active Recovery",
                    "exercises": [
                        {
                            "name": "Complete Rest or Light Cardio",
                            "sets": 1,
                            "reps": "Light activity only",
                            "notes": "Keep cardio minimal to preserve calories for growth.",
                        }
                    ],
                },
            },
        },
        "weeks_8_14": {
            "name": "Phase 2: Progressive Overload (Weeks 8-14)",
            "focus": "Increase weights by 5-10 lbs or add reps",
            "progression": "Add weight or increase volume (sets/reps)",
            "days": {
                "day_1": {
                    "name": "Upper Body A - Increased Volume",
                    "exercises": [
                        {
                            "name": "Barbell or Dumbbell Bench Press",
                            "sets": 4,
                            "reps": "6-8",
                            "notes": "Increase to 4 sets. Keep weight challenging.",
                        },
                        {
                            "name": "Chest-Supported Row or Cable Row",
                            "sets": 4,
                            "reps": "8-10",
                            "notes": "Match the increase in bench press volume.",
                        },
                        {
                            "name": "Overhead Dumbbell Press",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Maintain current volume.",
                        },
                        {
                            "name": "Lat Pulldown or Assisted Pull-Ups",
                            "sets": 3,
                            "reps": "8-12",
                            "notes": "Back width. Increase weight if possible.",
                        },
                        {
                            "name": "Tricep Rope Pushdowns + Dumbbell Curls (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                            "notes": "Arm finisher.",
                        },
                        {
                            "name": "Machine Chest Fly",
                            "sets": 2,
                            "reps": "12-15",
                            "notes": "New exercise for added chest volume.",
                        },
                    ],
                },
                "day_2": {
                    "name": "Lower Body A - Increased Volume",
                    "exercises": [
                        {
                            "name": "Barbell Back Squat or Hack Squat",
                            "sets": 4,
                            "reps": "6-8",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Romanian Deadlift (RDL)",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Hamstring and glute.",
                        },
                        {
                            "name": "Leg Press",
                            "sets": 3,
                            "reps": "10-12",
                            "notes": "Quad hypertrophy.",
                        },
                        {
                            "name": "Seated or Lying Leg Curl",
                            "sets": 3,
                            "reps": "10-12",
                            "notes": "Hamstring isolation.",
                        },
                        {
                            "name": "Standing Calf Raises",
                            "sets": 4,
                            "reps": "10-15",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Smith Machine Hack Squat",
                            "sets": 2,
                            "reps": "12-15",
                            "notes": "Added quad volume.",
                        },
                    ],
                },
                "day_3": {
                    "name": "Rest or Light Mobility",
                    "exercises": [
                        {
                            "name": "Active Recovery",
                            "sets": 1,
                            "reps": "20-30 min",
                        }
                    ],
                },
                "day_4": {
                    "name": "Upper Body B - Increased Intensity",
                    "exercises": [
                        {
                            "name": "Incline Dumbbell Press",
                            "sets": 4,
                            "reps": "8-10",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Single-Arm Dumbbell Row",
                            "sets": 4,
                            "reps": "8-12 per side",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Cable Lateral Raises",
                            "sets": 4,
                            "reps": "12-15",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Face Pulls or Rear Delt Flys",
                            "sets": 3,
                            "reps": "12-15",
                        },
                        {
                            "name": "Incline Dumbbell Curls + Overhead Tricep Extension (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                        },
                        {
                            "name": "Machine Dip",
                            "sets": 2,
                            "reps": "10-12",
                            "notes": "Added tricep volume.",
                        },
                    ],
                },
                "day_5": {
                    "name": "Lower Body B - Posterior Focus",
                    "exercises": [
                        {
                            "name": "Trap Bar Deadlift or Hip Thrust",
                            "sets": 4,
                            "reps": "6-10",
                            "notes": "Increase to 4 sets.",
                        },
                        {
                            "name": "Bulgarian Split Squats or Walking Lunges",
                            "sets": 3,
                            "reps": "8-10 per leg",
                        },
                        {
                            "name": "Leg Extension",
                            "sets": 3,
                            "reps": "10-15",
                        },
                        {
                            "name": "Hanging Leg Raises or Cable Crunches",
                            "sets": 3,
                            "reps": "10-15",
                        },
                        {
                            "name": "Glute-Ham Raise or Machine Hamstring Curl",
                            "sets": 2,
                            "reps": "8-10",
                            "notes": "Added posterior chain volume.",
                        },
                    ],
                },
                "day_6_7": {
                    "name": "Rest / Active Recovery",
                    "exercises": [
                        {
                            "name": "Complete Rest or Light Cardio",
                            "sets": 1,
                            "reps": "Light activity only",
                        }
                    ],
                },
            },
        },
        "weeks_15_21": {
            "name": "Phase 3: Peak Hypertrophy & Deload (Weeks 15-21)",
            "focus": "Max hypertrophy with strategic deload in final week",
            "progression": "High volume, peak in week 20, deload week 21",
            "days": {
                "day_1": {
                    "name": "Upper Body A - Peak Volume",
                    "exercises": [
                        {
                            "name": "Barbell or Dumbbell Bench Press",
                            "sets": 4,
                            "reps": "6-8",
                            "notes": "Peak strength phase. Heavy weight.",
                        },
                        {
                            "name": "Chest-Supported Row or Cable Row",
                            "sets": 4,
                            "reps": "8-10",
                        },
                        {
                            "name": "Overhead Dumbbell Press",
                            "sets": 3,
                            "reps": "8-10",
                        },
                        {
                            "name": "Lat Pulldown or Assisted Pull-Ups",
                            "sets": 3,
                            "reps": "8-12",
                        },
                        {
                            "name": "Tricep Rope Pushdowns + Dumbbell Curls (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                        },
                        {
                            "name": "Machine Chest Fly",
                            "sets": 3,
                            "reps": "12-15",
                            "notes": "Increased from 2 to 3 sets.",
                        },
                        {
                            "name": "Cable Flys",
                            "sets": 2,
                            "reps": "12-15",
                            "notes": "Added chest volume.",
                        },
                    ],
                },
                "day_2": {
                    "name": "Lower Body A - Peak Volume",
                    "exercises": [
                        {
                            "name": "Barbell Back Squat or Hack Squat",
                            "sets": 4,
                            "reps": "6-8",
                        },
                        {
                            "name": "Romanian Deadlift (RDL)",
                            "sets": 3,
                            "reps": "8-10",
                        },
                        {
                            "name": "Leg Press",
                            "sets": 4,
                            "reps": "10-12",
                            "notes": "Increased from 3 to 4 sets.",
                        },
                        {
                            "name": "Seated or Lying Leg Curl",
                            "sets": 3,
                            "reps": "10-12",
                        },
                        {
                            "name": "Standing Calf Raises",
                            "sets": 4,
                            "reps": "10-15",
                        },
                        {
                            "name": "Smith Machine Hack Squat",
                            "sets": 3,
                            "reps": "12-15",
                            "notes": "Increased from 2 to 3 sets.",
                        },
                        {
                            "name": "Leg Extension",
                            "sets": 2,
                            "reps": "15-20",
                            "notes": "Added pump work.",
                        },
                    ],
                },
                "day_3": {
                    "name": "Rest or Light Mobility (Week 21: Complete Rest)",
                    "exercises": [
                        {
                            "name": "Active Recovery",
                            "sets": 1,
                            "reps": "20-30 min",
                        }
                    ],
                },
                "day_4": {
                    "name": "Upper Body B - Peak Hypertrophy",
                    "exercises": [
                        {
                            "name": "Incline Dumbbell Press",
                            "sets": 4,
                            "reps": "8-10",
                        },
                        {
                            "name": "Single-Arm Dumbbell Row",
                            "sets": 4,
                            "reps": "8-12 per side",
                        },
                        {
                            "name": "Cable Lateral Raises",
                            "sets": 4,
                            "reps": "12-15",
                        },
                        {
                            "name": "Face Pulls or Rear Delt Flys",
                            "sets": 3,
                            "reps": "12-15",
                        },
                        {
                            "name": "Incline Dumbbell Curls + Overhead Tricep Extension (superset)",
                            "sets": 3,
                            "reps": "10-12 each",
                        },
                        {
                            "name": "Machine Dip",
                            "sets": 3,
                            "reps": "10-12",
                            "notes": "Increased from 2 to 3 sets.",
                        },
                        {
                            "name": "EZ Bar Curl",
                            "sets": 2,
                            "reps": "12-15",
                            "notes": "Added arm volume.",
                        },
                    ],
                },
                "day_5": {
                    "name": "Lower Body B - Posterior Peak",
                    "exercises": [
                        {
                            "name": "Trap Bar Deadlift or Hip Thrust",
                            "sets": 4,
                            "reps": "6-10",
                        },
                        {
                            "name": "Bulgarian Split Squats or Walking Lunges",
                            "sets": 3,
                            "reps": "8-10 per leg",
                        },
                        {
                            "name": "Leg Extension",
                            "sets": 3,
                            "reps": "10-15",
                        },
                        {
                            "name": "Hanging Leg Raises or Cable Crunches",
                            "sets": 3,
                            "reps": "10-15",
                        },
                        {
                            "name": "Glute-Ham Raise or Machine Hamstring Curl",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Increased from 2 to 3 sets.",
                        },
                        {
                            "name": "Machine Leg Curl",
                            "sets": 2,
                            "reps": "12-15",
                            "notes": "Added hamstring volume.",
                        },
                    ],
                },
                "day_6_7": {
                    "name": "Rest / Active Recovery (Week 21: Complete Rest)",
                    "exercises": [
                        {
                            "name": "Complete Rest or Light Cardio",
                            "sets": 1,
                            "reps": "Light activity only",
                        }
                    ],
                },
            },
        },
    },
    "nutrition_guidelines": {
        "caloric_surplus": "250-500 calories above maintenance",
        "protein": "0.8-1g per lb of bodyweight",
        "carbs": "Adjust based on energy levels",
        "fats": "0.3-0.4g per lb of bodyweight",
        "meal_frequency": "4-5 meals per day",
        "tips": [
            "Eat in a caloric surplus to maximize muscle growth",
            "Prioritize protein intake at every meal",
            "Time carbs around workouts for performance",
            "Stay hydrated: aim for 3-4 liters of water daily",
            "Track your food intake to ensure consistency",
        ],
    },
    "supplementation": [
        "Creatine Monohydrate: 5g daily",
        "Whey Protein: 1-2 scoops post-workout or as needed",
        "Multivitamin: 1 daily with food",
        "Omega-3 Fish Oil: 2-3g daily",
        "Vitamin D3: 2,000-4,000 IU daily",
    ],
    "recovery_tips": [
        "Sleep 7-9 hours per night",
        "Take 1-2 minutes rest between heavy compound sets",
        "Take 60-90 seconds rest between isolation exercises",
        "Stretch and foam roll daily",
        "Consider deload week every 4-6 weeks",
        "Track your workouts for progressive overload",
    ],
}

# Sample beginner plan
BEGINNER_FULL_BODY_PLAN = {
    "name": "12-Week Beginner Full-Body Program",
    "description": "Perfect for beginners. 3 days per week with compound movements and proper form emphasis.",
    "duration_weeks": 12,
    "weeks": {
        "weeks_1_4": {
            "name": "Phase 1: Foundation (Weeks 1-4)",
            "focus": "Learn proper form and build consistency",
            "days": {
                "day_1": {
                    "name": "Full Body A",
                    "exercises": [
                        {
                            "name": "Barbell Back Squat",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Master the squat form",
                        },
                        {
                            "name": "Barbell Bench Press",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Foundation chest exercise",
                        },
                        {
                            "name": "Barbell Bent-Over Row",
                            "sets": 3,
                            "reps": "8-10",
                            "notes": "Back strength",
                        },
                    ],
                },
                "day_2": {
                    "name": "Full Body B",
                    "exercises": [
                        {
                            "name": "Deadlift",
                            "sets": 2,
                            "reps": "5-6",
                            "notes": "Master the deadlift",
                        },
                        {
                            "name": "Incline Dumbbell Press",
                            "sets": 3,
                            "reps": "8-10",
                        },
                        {
                            "name": "Lat Pulldown",
                            "sets": 3,
                            "reps": "8-10",
                        },
                    ],
                },
                "day_3": {
                    "name": "Full Body C",
                    "exercises": [
                        {
                            "name": "Leg Press",
                            "sets": 3,
                            "reps": "10-12",
                        },
                        {
                            "name": "Dumbbell Bench Press",
                            "sets": 3,
                            "reps": "8-10",
                        },
                        {
                            "name": "Assisted Pull-Ups",
                            "sets": 3,
                            "reps": "8-12",
                        },
                    ],
                },
            },
        },
    },
}

SAMPLE_PLANS = {
    "muscle_building_21": MUSCLE_BUILDING_21_WEEK_PLAN,
    "beginner_12": BEGINNER_FULL_BODY_PLAN,
}
