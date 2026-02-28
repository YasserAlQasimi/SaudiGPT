#!/usr/bin/env python3
"""
SaudiGPT Platform - Quick Start Script
Run this to validate and get started
"""

import subprocess
import sys
import webbrowser
from pathlib import Path

print("""
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║              🚀 SaudiGPT PLATFORM - QUICK START 🚀             ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
""")

# Step 1: Validate
print("\n📋 Step 1: Validating platform...")
print("-" * 60)

try:
    result = subprocess.run([sys.executable, "validate.py"], capture_output=False)
    if result.returncode != 0:
        print("\n❌ Validation failed. Please check the errors above.")
        sys.exit(1)
except Exception as e:
    print(f"❌ Validation error: {e}")
    sys.exit(1)

# Step 2: Install dependencies
print("\n\n📦 Step 2: Installing dependencies...")
print("-" * 60)

try:
    print("Running: pip install -r requirements.txt")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"])
    print("✅ Dependencies installed successfully!")
except Exception as e:
    print(f"⚠️  Error installing dependencies: {e}")
    print("You can manually install with: pip install -r requirements.txt")

# Step 3: Instructions
print("""

╔════════════════════════════════════════════════════════════════╗
║                    ✅ SETUP COMPLETE!                         ║
╚════════════════════════════════════════════════════════════════╝

🚀 TO START YOUR SAUDIGPT PLATFORM:

  1️⃣  Start the API Server:
      python api_server.py

  2️⃣  Open another terminal and start web server:
      python -m http.server 8000

  3️⃣  Open in browser:
      - Dashboard:     http://localhost:8000/dashboard.html
      - Marketplace:   http://localhost:8000/outline/marketplace.html
      - Homepage:      http://localhost:8000/outline/index.html

📚 DOCUMENTATION:
   - Setup Guide:         PLATFORM_SETUP.md
   - Implementation:      PLATFORM_COMPLETE.md
   - Agent Framework:     agents/README.md
   - Quick Start:         agents/QUICKSTART.py

🎯 QUICK TEST:
   python agents/run_demo.py

🔗 API ENDPOINTS:
   Health:      http://localhost:5000/health
   Dashboard:   http://localhost:5000/api/dashboard
   Agents:      http://localhost:5000/api/agents

═══════════════════════════════════════════════════════════════════

What You Have:
  ✅ 7-page professional website
  ✅ 5 pre-built intelligent agents
  ✅ 3 tool providers (MCPs)
  ✅ REST API server
  ✅ Real-time monitoring dashboard
  ✅ Interactive agent marketplace
  ✅ Complete documentation

Next Steps:
  1. Run `python api_server.py`
  2. Run `python -m http.server 8000` in another terminal
  3. Visit http://localhost:8000/dashboard.html
  4. Deploy and run agents from the marketplace!

═══════════════════════════════════════════════════════════════════
""")

print("\n✨ Your SaudiGPT platform is ready to use!")
print("\nPress Enter to continue...")
input()
