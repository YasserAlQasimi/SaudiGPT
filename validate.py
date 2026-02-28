#!/usr/bin/env python3
"""
AgentOS Platform Validator
Verifies all components are in place and functional
"""

import os
import sys
import json
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_check(status, text):
    icon = "✅" if status else "❌"
    print(f"{icon} {text}")

def check_files():
    print_header("FILE VALIDATION")
    
    required_files = {
        "api_server.py": "REST API Server",
        "dashboard.html": "Real-time Dashboard",
        "requirements.txt": "Python Dependencies",
        "PLATFORM_SETUP.md": "Setup Guide",
        "PLATFORM_COMPLETE.md": "Implementation Guide",
        "agents/core/agent.py": "Agent Base Class",
        "agents/available_agents.py": "Pre-built Agents",
        "agents/mcp_servers/mcps.py": "Tool Providers",
        "agents/run_demo.py": "Demo Script",
        "outline/index.html": "Homepage",
        "outline/marketplace.html": "Agent Marketplace",
        "outline/styles.css": "Global Styles",
    }
    
    all_good = True
    for file_path, description in required_files.items():
        exists = Path(file_path).exists()
        print_check(exists, f"{description}: {file_path}")
        if not exists:
            all_good = False
    
    return all_good

def check_api_imports():
    print_header("API SERVER VALIDATION")
    
    try:
        # Check if Flask can be imported
        import flask
        print_check(True, "Flask module available")
    except ImportError:
        print_check(False, "Flask module NOT installed - Run: pip install -r requirements.txt")
        return False
    
    try:
        import flask_cors
        print_check(True, "Flask-CORS module available")
    except ImportError:
        print_check(False, "Flask-CORS module NOT installed - Run: pip install -r requirements.txt")
        return False
    
    # Check API structure
    try:
        with open('api_server.py', 'r') as f:
            content = f.read()
            checks = {
                "Flask app": "app = Flask(__name__)" in content,
                "CORS enabled": "CORS(app)" in content,
                "Health endpoint": "@app.route('/health'" in content,
                "Agent endpoints": "@app.route('/api/agents" in content,
                "Dashboard endpoint": "@app.route('/api/dashboard'" in content,
                "MCP endpoint": "@app.route('/api/mcp" in content,
            }
            
            for check_name, result in checks.items():
                print_check(result, f"API has {check_name}")
                if not result:
                    return False
    except Exception as e:
        print_check(False, f"Error reading api_server.py: {e}")
        return False
    
    return True

def check_agent_framework():
    print_header("AGENT FRAMEWORK VALIDATION")
    
    try:
        # Add agents to path
        sys.path.insert(0, 'agents')
        
        from available_agents import get_agent_by_name, AVAILABLE_AGENTS
        
        print_check(True, f"Framework imports successfully")
        print_check(len(AVAILABLE_AGENTS) > 0, f"Found {len(AVAILABLE_AGENTS)} agents")
        
        agent_names = ['support', 'analyst', 'email', 'sales', 'writer']
        for agent_name in agent_names:
            agent = get_agent_by_name(agent_name)
            print_check(agent is not None, f"Agent available: {agent_name}")
            if agent is None:
                return False
        
        # Try to get status of an agent
        agent = get_agent_by_name('support')
        status = agent.get_status()
        print_check('status' in status, "Agent status tracking works")
        
        return True
    except Exception as e:
        print_check(False, f"Agent framework error: {e}")
        return False

def check_website():
    print_header("WEBSITE VALIDATION")
    
    html_files = {
        "outline/index.html": "Homepage",
        "outline/marketplace.html": "Marketplace",
        "outline/login.html": "Login",
        "outline/signup.html": "Signup",
        "outline/playground.html": "Playground",
        "outline/subscription.html": "Pricing",
        "outline/payment.html": "Checkout",
        "dashboard.html": "Dashboard",
    }
    
    all_good = True
    for file_path, name in html_files.items():
        if Path(file_path).exists():
            with open(file_path, 'r') as f:
                content = f.read()
                has_content = len(content) > 100
                print_check(has_content, f"{name}: {file_path}")
                if not has_content:
                    all_good = False
        else:
            print_check(False, f"{name}: {file_path} NOT FOUND")
            all_good = False
    
    return all_good

def check_documentation():
    print_header("DOCUMENTATION VALIDATION")
    
    docs = {
        "PLATFORM_SETUP.md": "Setup Guide",
        "PLATFORM_COMPLETE.md": "Implementation Guide",
        "agents/README.md": "Agent Framework Docs",
        "agents/QUICKSTART.py": "Quick Start Guide",
    }
    
    all_good = True
    for file_path, name in docs.items():
        if Path(file_path).exists():
            with open(file_path, 'r') as f:
                content = f.read()
                has_content = len(content) > 100
                print_check(has_content, f"{name}")
                if not has_content:
                    all_good = False
        else:
            print_check(False, f"{name} NOT FOUND")
            all_good = False
    
    return all_good

def print_summary(results):
    print_header("SUMMARY")
    
    total = len(results)
    passed = sum(1 for r in results.values() if r)
    percentage = (passed / total * 100) if total > 0 else 0
    
    for check_name, result in results.items():
        icon = "✅" if result else "❌"
        print(f"{icon} {check_name}")
    
    print(f"\nOverall: {passed}/{total} checks passed ({percentage:.0f}%)")
    
    if passed == total:
        print("\n🎉 All checks passed! Your AgentOS platform is ready to run!")
        print("\nQuick start:")
        print("1. pip install -r requirements.txt")
        print("2. python api_server.py")
        print("3. Open dashboard.html in browser")
    else:
        print("\n⚠️  Some checks failed. Please review the errors above.")
    
    return passed == total

def main():
    print("\n" + "="*60)
    print("  AgentOS Platform Validator")
    print("="*60)
    
    results = {
        "File Presence": check_files(),
        "API Server Setup": check_api_imports(),
        "Agent Framework": check_agent_framework(),
        "Website Files": check_website(),
        "Documentation": check_documentation(),
    }
    
    success = print_summary(results)
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
