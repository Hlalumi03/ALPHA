# 🚀 Quick Start Guide - 5 Minutes to Running

## Step 1: Start Backend (2 minutes)

```powershell
# Open PowerShell in the Alpha directory
cd c:\Users\sabas\Music\Alpha

# Activate Python environment
.\venv\Scripts\Activate.ps1

# Start the server
uvicorn main:app --reload --port 8000
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

✅ Backend ready at: `http://localhost:8000`

---

## Step 2: Start Frontend (3 minutes)

```powershell
# Open NEW PowerShell window
cd c:\Users\sabas\Music\Alpha\frontend

# Install dependencies (first time only)
npm install

# Start frontend
npm start
```

**Expected Behavior:**
- Browser automatically opens to `http://localhost:3000`
- You see the login/register page

✅ Frontend ready at: `http://localhost:3000`

---

## Step 3: Test Registration (< 1 minute)

1. **Fill Registration Form:**
   - First Name: `John`
   - Last Name: `Doe`
   - Email: `john@example.com`
   - Password: `password123`

2. **Click "Create Profile"**

3. **Expected Result:**
   - Form submits
   - Dashboard appears with your info
   - ✅ Success!

---

## Step 4: Test Login (< 1 minute)

1. **Click "Logout"** button on dashboard
2. **Click "Login here"**
3. **Fill Login Form:**
   - Email: `john@example.com`
   - Password: `password123`
4. **Click "Login"**
5. **Expected Result:**
   - Dashboard appears again
   - ✅ Success!

---

## That's It! 🎉

You now have a fully working authentication system with:
- ✅ User registration
- ✅ User login
- ✅ Persistent sessions
- ✅ User dashboard
- ✅ Clean architecture

---

## Useful URLs

| URL | Purpose |
|-----|---------|
| `http://localhost:3000` | Frontend application |
| `http://localhost:8000` | Backend API |
| `http://localhost:8000/docs` | API documentation (Swagger UI) |
| `http://localhost:8000/redoc` | Alternative API docs |

---

## Common Issues

### Issue: Backend won't start
```
ERROR: Address already in use
```
**Solution**: Change port number
```powershell
uvicorn main:app --reload --port 8001
```

### Issue: Frontend shows "Cannot GET /api/auth/register"
**Solution**: Backend is not running. Start it first (Step 1).

### Issue: Npm install fails
**Solution**: Clear cache and retry
```powershell
rm -r node_modules package-lock.json
npm install
```

### Issue: Database error
**Solution**: Reset database
```powershell
python database_utils.py reset
# Then restart backend
```

---

## Network Monitoring (Optional)

To see what's happening behind the scenes:

1. Open browser DevTools: **F12**
2. Go to **Network** tab
3. Register/Login
4. Watch the requests:
   - `POST /api/auth/register` or `POST /api/auth/login`
   - See request body and response
   - Notice the `access_token` in response

---

## File Locations Reference

```
Backend Files:
- main.py                    ← FastAPI app
- app/                       ← Source code
- requirements.txt           ← Dependencies
- .env                       ← Configuration
- users.db                   ← Database (created automatically)

Frontend Files:
- frontend/src/              ← Source code
- frontend/package.json      ← Dependencies
- frontend/.env              ← Configuration
```

---

## Next Steps After Getting It Working

1. **Explore the Architecture**
   - Read `PROJECT_SUMMARY.md` to understand the structure
   - Read `ARCHITECTURE_DIAGRAM.md` to see data flow

2. **Examine the Code**
   - Backend: Check `app/presentation/auth_routes.py` to see endpoints
   - Frontend: Check `frontend/src/presentation/components/` to see UI

3. **Test Endpoints**
   - Open `http://localhost:8000/docs`
   - Try register/login endpoints directly
   - See request/response formats

4. **Try Advanced Testing**
   - Register with duplicate email (should fail)
   - Login with wrong password (should fail)
   - Close browser and reopen (token persists)

---

## Commands Cheat Sheet

```powershell
# Backend
uvicorn main:app --reload --port 8000         # Start server
python database_utils.py reset                 # Reset database
python database_utils.py info                  # Show DB info

# Frontend
npm install                                    # Install dependencies
npm start                                      # Start dev server
npm run build                                  # Build for production
npm test                                       # Run tests

# Navigation
cd c:\Users\sabas\Music\Alpha                 # Backend directory
cd c:\Users\sabas\Music\Alpha\frontend        # Frontend directory
```

---

## Documentation Files

| File | Purpose |
|------|---------|
| `COMPLETION_CHECKLIST.md` | What's included in the project |
| `PROJECT_SUMMARY.md` | Full project overview |
| `SETUP_AND_TESTING.md` | Detailed setup and test guide |
| `ARCHITECTURE_DIAGRAM.md` | Architecture and data flow visuals |
| `QUICK_START.md` | This file |

---

## Architecture Layers (Simple Version)

```
FRONTEND (React)
    ↓
FORMS (RegisterForm, LoginForm)
    ↓
USE CASES (validation logic)
    ↓
API CLIENT (HTTP requests)
    ↓
BACKEND (FastAPI)
    ↓
USE CASES (business logic)
    ↓
DATABASE (SQLite)
    ↓
RESPONSE (back to frontend)
```

---

## Success Criteria ✅

After following this guide, you should have:

- [x] Backend running at `http://localhost:8000`
- [x] Frontend running at `http://localhost:3000`
- [x] Ability to register new users
- [x] Ability to login with registered users
- [x] User data displayed on dashboard
- [x] Ability to logout
- [x] Session persists after page refresh

---

## Need Help?

1. **Check the error message** - It usually tells you what's wrong
2. **Check the "Common Issues" section** above
3. **Read `SETUP_AND_TESTING.md`** for detailed troubleshooting
4. **Check `ARCHITECTURE_DIAGRAM.md`** to understand data flow

---

## 🎯 You're all set!

Your full-stack authentication system is ready to use. Enjoy! 🚀

---

**Pro Tips:**
- 💡 Use `--reload` flag on backend during development (auto-restarts on file change)
- 💡 Use DevTools (F12) to monitor network requests
- 💡 Check `localStorage` in DevTools to see stored tokens
- 💡 Use API docs at `http://localhost:8000/docs` to test endpoints directly
