# 🔧 Troubleshooting & Deployment Guide

## Troubleshooting

### Common Issues & Solutions

#### 1. App won't start
**Error:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
```bash
# Reinstall dependencies
uv sync

# Run app
uv run streamlit run streamlit_app.py
```

#### 2. Database errors
**Error:** `sqlite3.OperationalError: database is locked`

**Solution:**
```bash
# Close other connections to database
# Stop all running Streamlit instances
# Delete the corrupted database
rm workout_data.db

# Restart the app
uv run streamlit run streamlit_app.py
```

#### 3. Data disappeared after restart
**Likely Cause:** Database file is in temp directory

**Solution:**
- Ensure you're running app from same directory
- Database file `workout_data.db` should be in app root
- Check file exists: `ls -la workout_data.db`

#### 4. Can't login with demo credentials
**Solution:**
```bash
# Check DEMO_MODE is enabled (default)
echo $DEMO_MODE  # Should show "true" or be unset

# If needed, explicitly set it
export DEMO_MODE=true
uv run streamlit run streamlit_app.py
```

#### 5. Charts not displaying
**Cause:** No workout data logged yet

**Solution:**
- Log at least one workout first
- Go to "Log Workout" tab
- Fill in exercise details and submit
- Refresh the Progress tab

#### 6. App running slow
**Solution:**
- Clear browser cache (Ctrl+Shift+Delete)
- Restart Streamlit app
- Check database file isn't huge: `ls -lh workout_data.db`
- If >100MB, consider archiving old data

#### 7. Browser shows "StreamlitAPIException"
**Solution:**
```bash
# Restart app with verbose logging
uv run streamlit run streamlit_app.py --logger.level=info

# Check for Python errors in terminal
# Review the error message carefully
```

---

## Development

### Project Structure
```
Workout-tracker/
├── streamlit_app.py          # Main app entry point
├── database.py                # Database functions
├── auth.py                    # Authentication logic
├── workout_plans.py           # Pre-built workout plans
├── .streamlit/
│   └── config.toml           # Streamlit configuration
├── README.md                  # Main documentation
├── QUICKSTART.md              # Quick start guide
├── USAGE_GUIDE.md             # Detailed usage
├── DATABASE_SCHEMA.md         # DB structure reference
├── pyproject.toml             # Dependencies
└── workout_data.db            # SQLite database (auto-created)
```

### Running in Development

**Standard Development:**
```bash
uv run streamlit run streamlit_app.py
```

**With Debug Output:**
```bash
uv run streamlit run streamlit_app.py --logger.level=debug
```

**Hot Reload (Auto-reloads on save):**
```bash
# Streamlit does this by default
uv run streamlit run streamlit_app.py
# Press 'r' in terminal to rerun
# Press 'c' to clear cache
```

---

## Deployment

### Local Deployment (Windows/Mac/Linux)

**Requirements:**
- Python 3.10+
- Git

**Steps:**
1. Clone repo: `git clone https://github.com/roshanjamkatel/Workout-tracker.git`
2. Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`
3. Install deps: `uv sync`
4. Run: `uv run streamlit run streamlit_app.py`
5. Open browser to `http://localhost:8501`

### Streamlit Cloud Deployment

**Requirements:**
- GitHub account
- Streamlit Cloud account (free)

**Steps:**

1. **Push to GitHub**
   ```bash
   git push origin main
   ```

2. **Go to Streamlit Cloud**
   - Visit https://share.streamlit.io
   - Click "New app"
   - Select your repo and branch
   - Set main file: `streamlit_app.py`
   - Deploy!

3. **Configure Secrets** (for production)
   - In Streamlit Cloud dashboard
   - Settings → Secrets
   - Add: `DEMO_MODE = false`
   - Add Apple OAuth credentials

4. **Share Your App**
   - App will get a unique URL
   - Share with others!

### Docker Deployment

**Create Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files
COPY pyproject.toml .
COPY uv.lock .

# Install dependencies
RUN uv sync

# Copy app files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Run app
CMD ["uv", "run", "streamlit", "run", "streamlit_app.py"]
```

**Build and Run:**
```bash
# Build image
docker build -t workout-tracker .

# Run container
docker run -p 8501:8501 workout-tracker
```

### Production Configuration

**Environment Variables:**
```bash
# Production mode (disable demo)
export DEMO_MODE=false

# Database location (optional)
export DB_PATH=/var/lib/workout-tracker/data.db

# Streamlit config
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

**Security Checklist:**
- [ ] Set `DEMO_MODE=false`
- [ ] Configure real Apple OAuth
- [ ] Use HTTPS (required for Apple OAuth)
- [ ] Database on encrypted drive
- [ ] Regular backups
- [ ] Monitor disk space
- [ ] Update dependencies regularly

---

## Scaling Considerations

### For Large User Base

1. **Database Upgrade**
   - SQLite → PostgreSQL
   - Update connection in `database.py`
   - Benefits: Multiple users, better performance

2. **Cloud Deployment**
   - Use Streamlit Cloud or AWS/GCP
   - Cloudflare for caching
   - CDN for static assets

3. **Monitoring**
   - Add error tracking (Sentry)
   - Monitor performance (DataDog)
   - Log analysis (ELK stack)

4. **Code Optimization**
   - Add database indexes
   - Cache computed results
   - Optimize queries

### For Heavy Analytics

1. **Data Warehouse**
   - Export to BigQuery/Redshift
   - Aggregate statistics
   - Historical trends

2. **Machine Learning**
   - Predict 1RM (one-rep max)
   - Recommend exercises
   - Injury risk assessment

---

## Maintenance

### Regular Tasks

**Daily:**
- Monitor error logs
- Check app availability
- Respond to user issues

**Weekly:**
- Backup database
- Review usage statistics
- Update documentation

**Monthly:**
- Review performance metrics
- Plan feature improvements
- Update dependencies

**Quarterly:**
- Major feature releases
- Performance optimization
- Security audit

### Backup Strategy

**Automated Backups:**
```bash
# Daily backup script (cron job)
0 2 * * * cp /path/to/workout_data.db /backups/workout_data.$(date +\%Y\%m\%d).db
```

**Manual Backup:**
```bash
cp workout_data.db workout_data.backup.$(date +%Y%m%d)
```

**Restore:**
```bash
cp workout_data.backup.20261128 workout_data.db
# Restart app
```

---

## Performance Optimization

### Database Optimization

**Add Indexes** (for 10k+ records):
```python
# In database.py, after table creation
cursor.execute("CREATE INDEX IF NOT EXISTS idx_user_id ON workout_logs(user_id)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_exercise ON workout_logs(exercise_name)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_date ON workout_logs(date)")
```

**Query Optimization:**
- Limit result sets: `LIMIT 100`
- Filter by date range: `WHERE date BETWEEN ? AND ?`
- Avoid full table scans

### App Optimization

**Streamlit Caching:**
```python
import streamlit as st

@st.cache_data
def get_expensive_data():
    # Computed once, cached after
    return processed_data
```

**Client-Side Optimization:**
- Lazy load charts
- Paginate large tables
- Compress images

---

## Security

### Best Practices

1. **Environment Secrets**
   - Never hardcode credentials
   - Use environment variables
   - Use Streamlit Secrets for Cloud

2. **Database Security**
   - Use HTTPS only
   - Encrypt sensitive data
   - Regular security updates

3. **User Authentication**
   - Implement real Apple OAuth (production)
   - Session timeout: 30 minutes
   - Logout clears session

4. **Data Privacy**
   - Each user's data isolated by ID
   - No cross-user data exposure
   - Comply with GDPR/privacy laws

### SQL Injection Prevention

Currently safe because we use parameterized queries:
```python
# Safe (parameterized)
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

# Dangerous (don't do this!)
# cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
```

---

## Monitoring & Logging

### Enable Detailed Logging
```bash
uv run streamlit run streamlit_app.py --logger.level=debug
```

### Log Analysis
```bash
# Check for errors in app
grep -i "error" ~/.streamlit/logs/app.log

# Monitor database access
sqlite3 workout_data.db ".mode line" "SELECT * FROM sqlite_master;"
```

### Health Check
```bash
# Simple health endpoint
curl http://localhost:8501/health
```

---

## Support & Troubleshooting Resources

### Documentation
- **[README.md](README.md)** - Full feature documentation
- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 5 minutes
- **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Detailed feature guide
- **[DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)** - Database reference

### External Resources
- [Streamlit Docs](https://docs.streamlit.io)
- [SQLite Docs](https://www.sqlite.org/docs.html)
- [Python Docs](https://docs.python.org/3/)

### Getting Help
1. Check documentation above
2. Search GitHub issues
3. Open a new GitHub issue
4. Contact maintainers

---

## Version History

### v1.0.0 (Current)
- Initial release
- Core features: logging, tracking, plans, analytics
- 21-week muscle building program included
- Apple auth (demo mode)
- Dashboard and progress analytics

### Planned Features
- Real Apple OAuth integration
- Mobile app
- Advanced ML recommendations
- Video form tracking
- Social features
- Cloud sync

---

**Last Updated:** November 2026
**Version:** 1.0.0

---

If you encounter issues not covered here, please open a GitHub issue with:
1. Description of the problem
2. Steps to reproduce
3. Error messages
4. Your environment (OS, Python version, etc.)

## Login with Google / Apple

Authentication uses Streamlit's built-in OIDC (`st.login`, requires `authlib`).
Create `.streamlit/secrets.toml` (git-ignored):

```toml
[auth]
redirect_uri = "http://localhost:8501/oauth2callback"
cookie_secret = "a-long-random-string"

[auth.google]
client_id = "..."
client_secret = "..."
server_metadata_url = "https://accounts.google.com/.well-known/openid-configuration"

[auth.apple]
client_id = "<Services ID>"
client_secret = "<JWT client secret generated from your Apple key>"
server_metadata_url = "https://appleid.apple.com/.well-known/openid-configuration"
client_kwargs = { prompt = "login", response_mode = "form_post" }
```

Only providers present in `[auth]` appear as buttons. Apple requires an HTTPS
redirect URI and a regularly regenerated JWT client secret.
