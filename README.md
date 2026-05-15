# 🚀 FSM - FastAPI Learning Project

FastAPI learning project with FastAPI skill usage.

## 📋 Prerequisites

- Python 3.14+ installed
- **uv** package manager installed

### Installing uv

If you don't have uv installed yet, follow the official installation guide:

👉 **[uv Installation Guide](https://docs.astral.sh/uv/getting-started/installation/)**

**Quick install commands:**

- **Linux/macOS:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **Windows (PowerShell):**
  ```powershell
  powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

After installation, restart your terminal or run `source ~/.bashrc` (Linux/macOS) to use uv.

## 🛠️ Setup Instructions

### 1️⃣ Install Dependencies with uv

First, navigate to the project root directory and sync all dependencies:

```bash
cd /path/to/fms
uv sync
```

✨ **Why uv sync?** It ensures everyone on the team has the exact same package versions, preventing "works on my machine" issues!

### 2️⃣ Activate Virtual Environment

After `uv sync`, activate the virtual environment:

#### 🐧 Linux / 🍎 macOS:
```bash
source .venv/bin/activate
```

#### 🪟 Windows (Command Prompt):
```cmd
.venv\Scripts\activate.bat
```

#### 🪟 Windows (PowerShell):
```powershell
.venv\Scripts\Activate.ps1
```

💡 **Tip:** You'll know it's activated when you see `(.venv)` at the beginning of your terminal prompt!

### 3️⃣ Configure Environment Variables

Before running the server, you need to create your environment configuration file.

#### 📄 Create Your .env File

Copy the example file to create your own `.env`:

```bash
# From project root
cp .env.example .env
```

#### ✏️ Edit Your .env File

Open `.env` in your editor and update the values. **At minimum, change the SECRET_KEY:**

```bash
# Generate a secure secret key
openssl rand -hex 32
```

Copy the output and paste it into your `.env` file:

```env
SECRET_KEY=your-generated-key-here
```

📚 **What's in the .env file?**

| Variable | What it does | Example Value |
|----------|--------------|---------------|
| `APP_NAME` | Your application name | `FSM` |
| `ENVIRONMENT` | Environment mode: `development`, `testing`, or `production` | `development` |
| `SECRET_KEY` | **CRITICAL:** Used for security (sessions, tokens). Each environment needs a unique key! | Generate with `openssl rand -hex 32` |
| `DEBUG` | Show detailed errors? `True` for dev, `False` for production | `True` |
| `HOST` | Server host address (0.0.0.0 = accessible from any IP) | `0.0.0.0` |
| `PORT` | Server port number | `8000` |
| `DATABASE_URL` | Database connection. For dev, we use SQLite file-based storage | `sqlite:///./data/dev.db` |
| `LOG_LEVEL` | Logging detail: `DEBUG`, `INFO`, `WARNING`, `ERROR` | `DEBUG` |

🔒 **IMPORTANT SECURITY NOTES:**
- **NEVER commit your `.env` file to Git!** (It's already in `.gitignore`)
- The `.env` file contains secrets that should NEVER be shared publicly
- Each team member should have their own `.env` file
- Each environment (dev, staging, production) needs a DIFFERENT `SECRET_KEY`

#### 🗄️ About the Database

**Where is the database stored?**

Your database file will be at `data/dev.db`.

```
fms/
├── data/
│   └── dev.db          ← Your SQLite database
├── .env                ← Your secrets (gitignored, you create this)
├── .env.example        ← Template with no real secrets (committed to Git)
└── backend/
```

**SQLite file-based vs in-memory:**
- `sqlite:///./data/dev.db` → **File-based** (recommended for dev)
  - Data persists between server restarts
  - You can inspect the database with tools like DB Browser for SQLite
  - Good for development where you want to keep data
  
- `sqlite:///:memory:` → **In-memory**
  - Data disappears when server stops
  - Faster but temporary
  - Good for automated testing

**Database tips:**
- The `data/` directory and `*.db` files are in `.gitignore` (each developer has their own database)
- To start fresh, just delete `data/dev.db` and restart the server

### 4️⃣ Start the FastAPI Development Server

Make sure you're in the **project root directory** (not inside `backend/`), then run:

```bash
fastapi dev
```

🔥 The server will start with hot-reload enabled!

### 5️⃣ Access the Application

- 🌐 **API:** http://localhost:8000
- 📚 **Interactive Docs (Swagger):** http://localhost:8000/docs
- 📖 **Alternative Docs (ReDoc):** http://localhost:8000/redoc

## 🎯 Quick Start Checklist

- [ ] Navigate to project root (`fms/`)
- [ ] Run `uv sync`
- [ ] Activate virtual environment (see commands above for your OS)
- [ ] Create `.env` file: `cp .env.example .env`
- [ ] Generate and set `SECRET_KEY` in `.env`: `openssl rand -hex 32`
- [ ] Review other settings in `.env` (defaults work for most dev setups)
- [ ] Run `fastapi dev`
- [ ] Open http://localhost:8000/docs in your browser
- [ ] Start coding! 🎉

## 🛑 Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

## 💡 Common Issues

### "fastapi: command not found"
- Make sure your virtual environment is activated!
- Look for `(.venv)` in your terminal prompt

### "ModuleNotFoundError"
- Run `uv sync` again to ensure all dependencies are installed

### "ValidationError" or "field required" when starting server
- You're missing required variables in your `.env` file
- Make sure you copied `.env.example` to `.env`
- Check that `SECRET_KEY` is set (generate with `openssl rand -hex 32`)
- Compare your `.env` with `.env.example` to see what's missing

### Server won't start / Port 8000 already in use

If you see an error like "Address already in use" or "Port 8000 is already in use", it means FastAPI is still running somewhere or another program is using that port.

**🐧 Linux / 🍎 macOS:**
```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process (replace PID with the number from above command)
kill -9 PID

# Or kill all processes on port 8000 in one command:
lsof -ti :8000 | xargs kill -9
```

**🪟 Windows (PowerShell):**
```powershell
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with the number from above command)
taskkill /PID PID /F
```

**🪟 Windows (Command Prompt):**
```cmd
# Find what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with the number from above command)
taskkill /PID PID /F
```

💡 **Tip:** The PID (Process ID) is the number in the last column of the netstat/lsof output.

**Alternative:** You can also restart your terminal or computer to stop all processes! 🔄

### Running from wrong directory
- Make sure you're in the project root (`fms/`), not inside `backend/` or other subdirectories
- Use `pwd` (Linux/Mac) or `cd` (Windows) to check your current directory

## �️ Database Management

### Where is my database?
Your SQLite database is at `data/dev.db`.

### How to reset the database
If you want to start with a clean database:

```bash
# From project root - make sure the server is stopped first!
rm data/dev1.db

# Then restart the server
fastapi dev
```

### Can I look inside the database?
Yes! You can use these tools to inspect your SQLite database:
- **[DB Browser for SQLite](https://sqlitebrowser.org/)** (GUI, beginner-friendly)
- **SQLite command line:** `sqlite3 data/dev.db`
- **VS Code extensions:** Search for "SQLite" in the extensions marketplace

### Different databases for different purposes
You can maintain multiple database files:
- `data/dev.db` → Your daily development database
- `data/test.db` → For running automated tests
- `data/backup.db` → Backup before major changes

Just change `DATABASE_URL` in your `.env` file to point to a different database.

### Why is the database not committed to Git?
- **Binary files:** Git can't merge database files if team members have conflicts
- **Personal data:** Each developer should have their own test data
- **Size concerns:** Databases grow over time and would bloat the repository
- **Security:** Test data might contain sensitive information

Instead, we commit:
- The schema/migration scripts (how to create the database)
- Seed data scripts (sample data for development)
- Never the actual `.db` files themselves

## �📚 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [uv Documentation](https://docs.astral.sh/uv/)

---

🤝 **Team Note:** We're all learning together! If you run into issues, don't hesitate to ask the team. 💪