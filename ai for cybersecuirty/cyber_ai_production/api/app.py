"""
Flask API Application
RESTful API for Cyber AI with Authentication, Rotating Logs & Prometheus Metrics
"""

import os
import sys
import logging
from logging.handlers import RotatingFileHandler
from functools import wraps
from flask import Flask, request, jsonify, render_template_string

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from core import CyberAI

# Try to import Prometheus metrics (optional)
try:
    from prometheus_flask_exporter import PrometheusMetrics
    PROMETHEUS_AVAILABLE = True
except ImportError:
    PROMETHEUS_AVAILABLE = False

logger = logging.getLogger("CyberAI")


def setup_logging(app: Flask):
    """Configure rotating file logging for production."""
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    # Rotating file handler - 10MB per file, keep 5 backups
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, 'cyber_ai.log'),
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    ))
    
    app.logger.addHandler(file_handler)
    logger.addHandler(file_handler)


def require_api_key(f):
    """
    Decorator to require API key for protected endpoints.
    
    Set API_SERVER_TOKEN environment variable to enable.
    If not set, authentication is disabled (development mode).
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        server_token = os.getenv('API_SERVER_TOKEN')
        
        # If no token configured, allow access (development mode)
        if not server_token:
            return f(*args, **kwargs)
        
        # Check Authorization header
        auth_header = request.headers.get('Authorization', '')
        
        if not auth_header.startswith('Bearer '):
            return jsonify({
                "success": False,
                "error": "Missing or invalid Authorization header",
                "message": "Use 'Authorization: Bearer <token>'"
            }), 401
        
        token = auth_header[7:]  # Remove 'Bearer ' prefix
        
        if token != server_token:
            logger.warning(f"Unauthorized API access attempt from {request.remote_addr}")
            return jsonify({
                "success": False,
                "error": "Invalid API token"
            }), 401
        
        return f(*args, **kwargs)
    return decorated


def create_app(config=None):
    """
    Create and configure Flask application
    
    Args:
        config: Optional configuration dictionary
        
    Returns:
        Configured Flask app
    """
    app = Flask(__name__)
    app.config.update(config or {})
    
    # Setup rotating logs
    setup_logging(app)
    
    # Setup Prometheus metrics if available
    if PROMETHEUS_AVAILABLE:
        metrics = PrometheusMetrics(app, path='/metrics')
        # Add custom metrics labels
        metrics.info('cyberai_app_info', 'CyberAI Application Info', version='5.0')
        logger.info("Prometheus metrics enabled at /metrics")
    else:
        logger.info("Prometheus metrics not available (install prometheus-flask-exporter)")
    
    # Initialize AI engine
    ai = CyberAI(config)
    
    # Routes
    @app.route('/')
    def index():
        """Serve web interface"""
        return render_template_string(HTML_TEMPLATE)
    
    @app.route('/api/query', methods=['POST'])
    @require_api_key
    def api_query():
        """
        Process AI query
        
        Request JSON:
            {
                "query": "user question",
                "mode": "focused" (optional)
            }
        
        Response JSON:
            {
                "success": true,
                "response": "AI response",
                "metadata": {...}
            }
            
        Authentication:
            Header: Authorization: Bearer <API_SERVER_TOKEN>
            (Only required if API_SERVER_TOKEN env var is set)
        """
        # Input validation
        try:
            data = request.get_json(force=False, silent=False)
        except Exception:
            return jsonify({
                "success": False,
                "message": "Invalid JSON payload"
            }), 400
        
        if not data or not isinstance(data, dict):
            return jsonify({
                "success": False,
                "message": "Request body must be a JSON object"
            }), 400
        
        query = data.get('query', '').strip()
        mode = data.get('mode', 'focused')
        
        # Validate query
        if not query:
            return jsonify({
                "success": False,
                "message": "Query is required and cannot be empty"
            }), 400
        
        # Security: limit query length to prevent abuse
        if len(query) > 5000:
            return jsonify({
                "success": False,
                "message": "Query too long (maximum 5000 characters)"
            }), 400
        
        # Validate mode
        valid_modes = ['focused', 'comprehensive', 'creative', 'predictive', 'autonomous']
        if mode not in valid_modes:
            return jsonify({
                "success": False,
                "message": f"Invalid mode. Must be one of: {', '.join(valid_modes)}"
            }), 400
        
        try:
            result = ai.process_query(query, mode)
            return jsonify(result)
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return jsonify({
                "success": False,
                "message": "Internal error processing query"
            }), 500
    
    @app.route('/api/status', methods=['GET'])
    def api_status():
        """Get system status"""
        status = ai.get_status()
        return jsonify(status)
    
    @app.route('/api/capabilities', methods=['GET'])
    def api_capabilities():
        """Get AI capabilities"""
        capabilities = ai.get_capabilities()
        return jsonify(capabilities)
    
    @app.route('/health', methods=['GET'])
    def health():
        """
        Health check endpoint for monitoring
        
        Returns:
            JSON with status, version, and basic system info
        """
        try:
            status_info = ai.get_status()
            return jsonify({
                "status": "healthy",
                "version": CyberAI.VERSION,
                "uptime_seconds": status_info.get("uptime_seconds", 0),
                "total_queries": status_info.get("total_queries", 0)
            }), 200
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return jsonify({
                "status": "unhealthy",
                "error": "System check failed"
            }), 503
    
    return app


# HTML Template
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cyber AI - Cybersecurity Intelligence</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        :root {
            --bg: #0a0e1a;
            --surface: #151b2e;
            --accent: #00d9ff;
            --accent-2: #00b8d4;
            --text: #e0e8f0;
            --text-dim: #8b95a5;
        }
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: var(--bg);
            color: var(--text);
            height: 100vh;
            display: flex;
            flex-direction: column;
        }
        .banner {
            background: linear-gradient(135deg, #00d9ff, #0095ff);
            padding: 1.5rem 2rem;
            text-align: center;
            font-size: 1.5rem;
            font-weight: bold;
            color: #0a0e1a;
            box-shadow: 0 4px 12px rgba(0, 217, 255, 0.3);
        }
        .container {
            flex: 1;
            overflow-y: auto;
            padding: 2rem;
            background: var(--bg);
        }
        .messages {
            max-width: 900px;
            margin: 0 auto;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }
        .message {
            padding: 1rem 1.5rem;
            border-radius: 12px;
            line-height: 1.6;
            white-space: pre-wrap;
            word-wrap: break-word;
        }
        .message.user {
            background: var(--surface);
            border-left: 4px solid var(--accent);
            margin-left: auto;
            max-width: 80%;
        }
        .message.assistant {
            background: linear-gradient(135deg, #151b2e, #1a2332);
            border-left: 4px solid var(--accent-2);
            max-width: 95%;
        }
        .message strong {
            color: var(--accent);
        }
        .message pre {
            background: #0a0e1a;
            padding: 1rem;
            margin: 0.5rem 0;
            border-left: 3px solid var(--accent);
            border-radius: 4px;
            overflow-x: auto;
        }
        .input-area {
            background: var(--surface);
            padding: 1rem 2rem;
            display: flex;
            gap: 1rem;
            align-items: center;
            box-shadow: 0 -4px 12px rgba(0, 0, 0, 0.3);
        }
        input {
            flex: 1;
            padding: 0.75rem 1rem;
            border: 2px solid var(--accent);
            border-radius: 8px;
            background: var(--bg);
            color: var(--text);
            font-size: 1rem;
        }
        input:focus {
            outline: none;
            border-color: var(--accent-2);
            box-shadow: 0 0 0 3px rgba(0, 217, 255, 0.1);
        }
        button {
            padding: 0.75rem 2rem;
            background: var(--accent);
            color: #0a0e1a;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1rem;
            font-weight: bold;
            transition: all 0.2s;
        }
        button:hover {
            background: var(--accent-2);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 217, 255, 0.3);
        }
        button:active {
            transform: translateY(0);
        }
        button.clear-btn {
            background: #ef4444;
        }
        button.clear-btn:hover {
            background: #dc2626;
        }
        .typing {
            color: var(--text-dim);
            font-style: italic;
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse {
            0%, 100% { opacity: 0.5; }
            50% { opacity: 1; }
        }
        .status-bar {
            padding: 0.5rem 2rem;
            background: #0a0e1a;
            border-top: 1px solid var(--surface);
            display: flex;
            justify-content: space-between;
            font-size: 0.875rem;
            color: var(--text-dim);
        }
        .status-indicator {
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10b981;
            margin-right: 0.5rem;
            animation: blink 2s infinite;
        }
        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
    </style>
</head>
<body>
    <div class="banner">
        🛡️ Cyber AI - Cybersecurity Intelligence Console
    </div>
    
    <div class="container">
        <div class="messages" id="messages"></div>
    </div>
    
    <div class="input-area">
        <input 
            type="text" 
            id="queryInput" 
            placeholder="Ask me anything about cybersecurity... (e.g., 'What is phishing?', 'How to prevent SQL injection?')"
            autofocus
        />
        <button onclick="sendQuery()">Send</button>
        <button class="clear-btn" onclick="clearChat()">Clear</button>
    </div>
    
    <div class="status-bar">
        <div>
            <span class="status-indicator"></span>
            <span id="statusText">System Online</span>
        </div>
        <div id="queryCount">Queries: 0</div>
    </div>
    
    <script>
        const messages = document.getElementById('messages');
        const input = document.getElementById('queryInput');
        const statusText = document.getElementById('statusText');
        const queryCount = document.getElementById('queryCount');
        
        let totalQueries = 0;
        
        // Load history
        loadHistory();
        
        // Load status
        loadStatus();
        
        function addMessage(role, text) {
            const div = document.createElement('div');
            div.className = `message ${role}`;
            div.innerHTML = formatMessage(text);
            messages.appendChild(div);
            messages.scrollTop = messages.scrollHeight;
            saveHistory();
        }
        
        function formatMessage(text) {
            // Convert markdown-like formatting
            text = text.replace(/\\n/g, '<br>');
            text = text.replace(/```([\\s\\S]*?)```/g, '<pre>$1</pre>');
            text = text.replace(/\\*\\*(.+?)\\*\\*/g, '<strong>$1</strong>');
            return text;
        }
        
        async function sendQuery() {
            const query = input.value.trim();
            if (!query) return;
            
            addMessage('user', query);
            input.value = '';
            totalQueries++;
            queryCount.textContent = `Queries: ${totalQueries}`;
            
            const typingDiv = document.createElement('div');
            typingDiv.className = 'message assistant typing';
            typingDiv.textContent = '🤔 Analyzing query...';
            messages.appendChild(typingDiv);
            
            try {
                const response = await fetch('/api/query', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({query, mode: 'focused'})
                });
                
                const data = await response.json();
                messages.removeChild(typingDiv);
                
                if (data.success) {
                    const responseText = data.friendly_response || data.response || data.message;
                    addMessage('assistant', responseText);
                } else {
                    addMessage('assistant', '❌ Error: ' + data.message);
                }
            } catch (error) {
                messages.removeChild(typingDiv);
                addMessage('assistant', '❌ Connection Error: ' + error.message);
            }
        }
        
        function clearChat() {
            if (confirm('Clear chat history?')) {
                messages.innerHTML = '';
                localStorage.removeItem('chatHistory');
                totalQueries = 0;
                queryCount.textContent = 'Queries: 0';
            }
        }
        
        function saveHistory() {
            localStorage.setItem('chatHistory', messages.innerHTML);
        }
        
        function loadHistory() {
            const history = localStorage.getItem('chatHistory');
            if (history) {
                messages.innerHTML = history;
                messages.scrollTop = messages.scrollHeight;
            }
        }
        
        async function loadStatus() {
            try {
                const response = await fetch('/api/status');
                const data = await response.json();
                if (data.total_queries) {
                    totalQueries = data.total_queries;
                    queryCount.textContent = `Queries: ${totalQueries}`;
                }
                statusText.textContent = `System Online - v${data.version}`;
            } catch (error) {
                console.error('Status load failed:', error);
            }
        }
        
        input.addEventListener('keypress', e => {
            if (e.key === 'Enter') sendQuery();
        });
        
        // Auto-refresh status every 30 seconds
        setInterval(loadStatus, 30000);
    </script>
</body>
</html>
"""
