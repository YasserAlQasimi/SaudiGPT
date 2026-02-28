"""
AgentOS API Server
Exposes agents as REST API endpoints using Gemini API
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import sys
from pathlib import Path
from datetime import datetime

# Add agents to path
agents_path = Path(__file__).parent / "agents"
sys.path.insert(0, str(agents_path))

from agents.gemini_agents import get_agent_by_name, AVAILABLE_AGENTS

app = Flask(__name__)
CORS(app)

# Store for active agents and executions
active_agents = {}
execution_history = []


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "agents_available": len(AVAILABLE_AGENTS)
    })


@app.route('/api/agents', methods=['GET'])
def list_agents():
    """List all available agents"""
    return jsonify({
        "success": True,
        "agents": AVAILABLE_AGENTS,
        "total": len(AVAILABLE_AGENTS)
    })


@app.route('/api/agents/<agent_id>', methods=['GET'])
def get_agent(agent_id):
    """Get specific agent details"""
    agent = get_agent_by_name(agent_id)
    
    if not agent:
        return jsonify({"error": f"Agent {agent_id} not found"}), 404
    
    status = agent.get_status()
    
    return jsonify({
        "success": True,
        "agent": {
            "id": agent_id,
            "name": agent.name,
            "description": agent.description,
            "tools": agent.tools,
            "status": status
        }
    })


@app.route('/api/agents/<agent_id>/run', methods=['POST'])
def run_agent(agent_id):
    """Execute an agent"""
    try:
        data = request.get_json()
        user_input = data.get('input', '')
        
        if not user_input:
            return jsonify({"error": "No input provided"}), 400
        
        # Get and run agent
        agent = get_agent_by_name(agent_id)
        if not agent:
            return jsonify({"error": f"Agent {agent_id} not found"}), 404
        
        result = agent.run(user_input)
        
        # Store execution
        execution_record = {
            "id": len(execution_history) + 1,
            "agent_id": agent_id,
            "agent_name": agent.name,
            "input": user_input,
            "result": result.get("result", result),
            "timestamp": datetime.now().isoformat(),
            "status": "completed" if result.get('success') else "failed"
        }
        execution_history.append(execution_record)
        
        response_payload = {
            "success": result.get('success', True),
            "execution": execution_record
        }
        if response_payload["success"] is False:
            response_payload["error"] = result.get("error") or execution_record.get("result", {}).get("error")

        return jsonify(response_payload)
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/agents/<agent_id>/deploy', methods=['POST'])
def deploy_agent(agent_id):
    """Deploy an agent (keep running)"""
    try:
        agent = get_agent_by_name(agent_id)
        if not agent:
            return jsonify({"error": f"Agent {agent_id} not found"}), 404
        
        deployment_id = f"{agent_id}_{datetime.now().timestamp()}"
        active_agents[deployment_id] = {
            "agent_id": agent_id,
            "agent_name": agent.name,
            "deployed_at": datetime.now().isoformat(),
            "executions": 0,
            "status": "running"
        }
        
        return jsonify({
            "success": True,
            "deployment": {
                "deployment_id": deployment_id,
                "agent_id": agent_id,
                "status": "deployed"
            }
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/agents/deployed', methods=['GET'])
def get_deployed_agents():
    """Get all deployed agents"""
    return jsonify({
        "success": True,
        "deployed_agents": list(active_agents.values()),
        "total": len(active_agents)
    })


@app.route('/api/executions', methods=['GET'])
def get_executions():
    """Get execution history"""
    limit = request.args.get('limit', 100, type=int)
    agent_filter = request.args.get('agent_id')
    
    filtered = execution_history
    if agent_filter:
        filtered = [e for e in filtered if e['agent_id'] == agent_filter]
    
    return jsonify({
        "success": True,
        "executions": filtered[-limit:],
        "total": len(filtered)
    })


@app.route('/api/executions/<int:execution_id>', methods=['GET'])
def get_execution(execution_id):
    """Get specific execution details"""
    for exec_record in execution_history:
        if exec_record['id'] == execution_id:
            return jsonify({
                "success": True,
                "execution": exec_record
            })
    
    return jsonify({"error": "Execution not found"}), 404


@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    """Get dashboard metrics"""
    total_executions = len(execution_history)
    successful = sum(1 for e in execution_history if e['status'] == 'completed')
    failed = sum(1 for e in execution_history if e['status'] == 'failed')
    
    # Agent usage stats
    agent_stats = {}
    for exec_record in execution_history:
        agent_id = exec_record['agent_id']
        if agent_id not in agent_stats:
            agent_stats[agent_id] = {"name": exec_record['agent_name'], "runs": 0}
        agent_stats[agent_id]["runs"] += 1
    
    return jsonify({
        "success": True,
        "dashboard": {
            "total_executions": total_executions,
            "successful_executions": successful,
            "failed_executions": failed,
            "success_rate": f"{(successful/total_executions*100):.1f}%" if total_executions > 0 else "0%",
            "deployed_agents": len(active_agents),
            "available_agents": len(AVAILABLE_AGENTS),
            "agent_stats": agent_stats,
            "recent_executions": execution_history[-5:] if execution_history else []
        }
    })


@app.route('/api/mcp/<mcp_type>/execute', methods=['POST'])
def execute_mcp(mcp_type):
    """Execute an MCP directly"""
    try:
        data = request.get_json()
        action = data.get('action')
        params = data.get('params', {})
        
        if mcp_type == 'database':
            result = db_mcp.execute(action, **params)
        elif mcp_type == 'email':
            result = email_mcp.execute(action, **params)
        elif mcp_type == 'analytics':
            result = analytics_mcp.execute(action, **params)
        else:
            return jsonify({"error": f"Unknown MCP: {mcp_type}"}), 400
        
        return jsonify({
            "success": True,
            "mcp": mcp_type,
            "action": action,
            "result": result
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/status', methods=['GET'])
def get_status():
    """Get overall system status"""
    return jsonify({
        "success": True,
        "status": {
            "server": "running",
            "timestamp": datetime.now().isoformat(),
            "agents_available": len(AVAILABLE_AGENTS),
            "agents_deployed": len(active_agents),
            "total_executions": len(execution_history),
            "mcps_available": ["database", "email", "analytics"]
        }
    })


# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║         AgentOS API Server Starting                            ║
    ╚════════════════════════════════════════════════════════════════╝
    
    🚀 Server running at: http://localhost:5000
    
    📚 Available Endpoints:
    
    AGENTS:
      GET  /api/agents                    - List all agents
      GET  /api/agents/<id>               - Get agent details
      POST /api/agents/<id>/run           - Run an agent
      POST /api/agents/<id>/deploy        - Deploy an agent
      GET  /api/agents/deployed           - Get deployed agents
    
    EXECUTIONS:
      GET  /api/executions                - Get execution history
      GET  /api/executions/<id>           - Get execution details
    
    DASHBOARD:
      GET  /api/dashboard                 - Get dashboard metrics
      GET  /api/status                    - Get system status
    
    MCPs:
      POST /api/mcp/<type>/execute        - Execute MCP directly
    
    HEALTH:
      GET  /health                        - Health check
    
    Press Ctrl+C to stop the server
    ╚════════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)
