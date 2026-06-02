#!/usr/bin/env python3
"""
NUST Balochistan Campus - High Availability Network Simulator
Single File Web Application with Python Backend
Combining SD-WAN Management and Network Simulation
"""

import http.server
import socketserver
import json
import threading
import webbrowser
from datetime import datetime
import time
import random
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

class HighAvailabilityNetwork:
    def __init__(self):
        self.devices = {
            'Internet': '🟢', 'ISP_Primary': '🟢', 'ISP_Backup': '🟡',
            'Router_Main': '🟢', 'Router_Backup': '🟡',
            'Core_Switch': '🟢', 'HR_VLAN': '🟢', 'Finance_VLAN': '🟢',
            'IT_VLAN': '🟢', 'Servers': '🟢'
        }
        self.performance = {
            'Uptime': '99.99%', 'Packet Loss': '0.01%',
            'Latency': '15 ms', 'Connections': 284
        }
        
    def simulate_failure(self, device):
        if device in self.devices:
            old_status = self.devices[device]
            self.devices[device] = '🔴'

            # Auto failover logic
            if device == 'Router_Main':
                self.devices['Router_Backup'] = '🟢'
            elif device == 'ISP_Primary':
                self.devices['ISP_Backup'] = '🟢'

            return True
        return False

    def fix_all(self):
        for device in self.devices:
            if 'Router' in device:
                self.devices[device] = '🟢' if device == 'Router_Main' else '🟡'
            elif 'ISP' in device:
                self.devices[device] = '🟢' if device == 'ISP_Primary' else '🟡'
            else:
                self.devices[device] = '🟢'
        return True

    def generate_network_diagram(self):
        """Generate network diagram and return as base64 image"""
        try:
            # Create network graph
            G = nx.DiGraph()

            # Add nodes
            nodes = [
                ('Internet', {'color': 'lightblue', 'status': self.devices['Internet']}),
                ('ISP_Primary', {'color': 'orange', 'status': self.devices['ISP_Primary']}),
                ('ISP_Backup', {'color': 'orange', 'status': self.devices['ISP_Backup']}),
                ('Router_Main', {'color': 'lightgreen', 'status': self.devices['Router_Main']}),
                ('Router_Backup', {'color': 'lightgreen', 'status': self.devices['Router_Backup']}),
                ('Core_Switch', {'color': 'yellow', 'status': self.devices['Core_Switch']}),
                ('HR_VLAN', {'color': 'pink', 'status': self.devices['HR_VLAN']}),
                ('Finance_VLAN', {'color': 'pink', 'status': self.devices['Finance_VLAN']}),
                ('IT_VLAN', {'color': 'pink', 'status': self.devices['IT_VLAN']})
            ]

            for node, attributes in nodes:
                G.add_node(node, **attributes)

            # Add edges
            edges = [
                ('Internet', 'ISP_Primary'),
                ('Internet', 'ISP_Backup'),
                ('ISP_Primary', 'Router_Main'),
                ('ISP_Backup', 'Router_Backup'),
                ('Router_Main', 'Core_Switch'),
                ('Router_Backup', 'Core_Switch'),
                ('Core_Switch', 'HR_VLAN'),
                ('Core_Switch', 'Finance_VLAN'),
                ('Core_Switch', 'IT_VLAN')
            ]

            for edge in edges:
                G.add_edge(*edge)

            # Create plot
            plt.figure(figsize=(12, 8))
            pos = nx.spring_layout(G, k=2, iterations=50)

            # Draw with colors and status
            node_colors = [G.nodes[node]['color'] for node in G.nodes()]
            nx.draw(G, pos, with_labels=True, node_color=node_colors,
                    node_size=2000, font_size=8, font_weight='bold',
                    edge_color='gray', arrows=True, arrowsize=20)

            # Add status indicators
            for node, (x, y) in pos.items():
                status = G.nodes[node]['status']
                plt.text(x, y-0.15, status, ha='center', va='center', 
                        fontsize=12, fontweight='bold',
                        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

            plt.title("NUST Campus - High Availability Network Topology\nOSPF + HSRP + SD-WAN Design", size=14)
            plt.axis('off')
            plt.tight_layout()

            # Convert plot to base64
            buf = io.BytesIO()
            plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
            buf.seek(0)
            img_base64 = base64.b64encode(buf.read()).decode('utf-8')
            plt.close()

            return img_base64

        except Exception as e:
            print(f"Error generating diagram: {e}")
            return None

class SDWANManager:
    def __init__(self):
        self.campus_data = {
            "NUST_Main_Campus": {
                "name": "🏫 Main Campus",
                "traffic": "2500 Mbps",
                "links": {
                    "Primary_ISP": {"status": "🟢", "latency": "8ms", "cost": 120000},
                    "Backup_ISP": {"status": "🟡", "latency": "15ms", "cost": 80000},
                    "MPLS": {"status": "🟢", "latency": "5ms", "cost": 200000}
                }
            },
            "NUST_Admin_Block": {
                "name": "🏢 Administration Block",
                "traffic": "800 Mbps",
                "links": {
                    "Primary_ISP": {"status": "🟢", "latency": "10ms", "cost": 80000},
                    "Backup_ISP": {"status": "🟡", "latency": "20ms", "cost": 60000},
                    "MPLS": {"status": "🟢", "latency": "8ms", "cost": 150000}
                }
            }
        }
        
        self.metrics = {
            "monthlyCost": 2040000,
            "costSavings": 0,
            "totalBandwidth": 1810.0,
            "studentsServed": "5,000+",
            "activeTunnels": 10
        }
        
        self.ha_network = HighAvailabilityNetwork()
        self.performance_history = {
            "traffic": [],
            "latency": [],
            "bandwidth": [],
            "timestamps": []
        }

    def simulate_failure(self, building, connection):
        if building in self.campus_data and connection in self.campus_data[building]["links"]:
            self.campus_data[building]["links"][connection]["status"] = "🔴"
            self.metrics["activeTunnels"] = max(0, self.metrics["activeTunnels"] - 1)
            return True
        return False

    def simulate_ha_failure(self, device):
        return self.ha_network.simulate_failure(device)

    def restore_all(self):
        # Restore SD-WAN connections
        for campus in self.campus_data.values():
            for link in campus["links"].values():
                if link["status"] == "🔴":
                    link["status"] = "🟢"
        self.metrics["activeTunnels"] = 10
        
        # Restore HA network
        self.ha_network.fix_all()
        return True

    def optimize_costs(self):
        self.metrics["costSavings"] = 714000
        self.metrics["monthlyCost"] = 1326000
        return True

    def get_live_data(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        
        # Generate realistic traffic data
        base_traffic = 2500
        traffic_variation = random.randint(-200, 200)
        current_traffic = base_traffic + traffic_variation
        
        # Update performance history
        self.performance_history["traffic"].append(current_traffic)
        self.performance_history["timestamps"].append(current_time)
        
        # Keep only last 10 data points
        for key in self.performance_history:
            if len(self.performance_history[key]) > 10:
                self.performance_history[key] = self.performance_history[key][-10:]
        
        return {
            "traffic": current_traffic,
            "timestamp": current_time,
            "ha_devices": self.ha_network.devices,
            "ha_performance": self.ha_network.performance
        }

    def get_network_diagram(self):
        return self.ha_network.generate_network_diagram()

class NetworkHandler(http.server.SimpleHTTPRequestHandler):
    manager = SDWANManager()
    
    def do_GET(self):
        if self.path == '/':
            self.serve_dashboard()
        elif self.path == '/api/data':
            self.serve_api_data()
        elif self.path == '/api/live':
            self.serve_live_data()
        elif self.path == '/api/diagram':
            self.serve_network_diagram()
        else:
            super().do_GET()
    
    def do_POST(self):
        if self.path == '/api/simulate_failure':
            self.handle_simulate_failure()
        elif self.path == '/api/simulate_ha_failure':
            self.handle_simulate_ha_failure()
        elif self.path == '/api/restore':
            self.handle_restore()
        elif self.path == '/api/optimize':
            self.handle_optimize()
        else:
            self.send_error(404)
    
    def serve_dashboard(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html_content = self.get_dashboard_html()
        self.wfile.write(html_content.encode())
    
    def serve_api_data(self):
        data = {
            "campus_data": self.manager.campus_data,
            "metrics": self.manager.metrics,
            "ha_devices": self.manager.ha_network.devices,
            "ha_performance": self.manager.ha_network.performance,
            "performance_history": self.manager.performance_history
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def serve_live_data(self):
        live_data = self.manager.get_live_data()
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(live_data).encode())
    
    def serve_network_diagram(self):
        diagram_data = self.manager.get_network_diagram()
        
        response = {
            "diagram": diagram_data
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())
    
    def handle_simulate_failure(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode())
            building = data.get('building')
            connection = data.get('connection')
            
            success = self.manager.simulate_failure(building, connection)
            
            response = {
                "success": success,
                "message": f"Failure simulated for {connection} at {building}" if success else "Failed to simulate failure"
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, f"Error: {str(e)}")
    
    def handle_simulate_ha_failure(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode())
            device = data.get('device')
            
            success = self.manager.simulate_ha_failure(device)
            
            response = {
                "success": success,
                "message": f"HA Failure simulated for {device}" if success else "Failed to simulate HA failure"
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
            
        except Exception as e:
            self.send_error(500, f"Error: {str(e)}")
    
    def handle_restore(self):
        success = self.manager.restore_all()
        
        response = {
            "success": success,
            "message": "All connections and devices restored successfully"
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())
    
    def handle_optimize(self):
        success = self.manager.optimize_costs()
        
        response = {
            "success": success,
            "message": "Cost optimization applied successfully"
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())
    
    def get_dashboard_html(self):
        return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NUST Campus - High Availability Network & SD-WAN</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        body {
            background: linear-gradient(135deg, #1E3A8A 0%, #FFFFFF 50%, #1E3A8A 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        .header {
            background: linear-gradient(135deg, #1E3A8A 0%, #FFFFFF 50%, #1E3A8A 100%);
            padding: 25px;
            border-radius: 15px;
            text-align: center;
            color: white;
            border: 3px solid #1E3A8A;
            margin-bottom: 20px;
        }

        .header h1 {
            font-size: 2.2rem;
            margin-bottom: 10px;
        }

        .header h3 {
            color: #1E3A8A;
            margin-bottom: 10px;
        }

        .header p {
            color: #1E3A8A;
            font-weight: bold;
            font-size: 1.1rem;
        }

        .control-panel {
            background: white;
            padding: 20px;
            border-radius: 10px;
            border: 2px solid #1E3A8A;
            margin-bottom: 20px;
        }

        .control-panel h3 {
            color: #1E3A8A;
            margin-bottom: 15px;
            text-align: center;
            font-size: 1.5rem;
        }

        .dropdowns {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }

        .dropdown-group label {
            display: block;
            margin-bottom: 5px;
            color: #1E3A8A;
            font-weight: bold;
        }

        .dropdown-group select {
            width: 100%;
            padding: 10px;
            border: 2px solid #1E3A8A;
            border-radius: 5px;
            font-size: 1rem;
            background: white;
        }

        .buttons {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
            margin-bottom: 15px;
        }

        .btn {
            padding: 12px;
            border: none;
            border-radius: 5px;
            font-size: 1rem;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
        }

        .btn-danger { background: #dc3545; color: white; }
        .btn-success { background: #28a745; color: white; }
        .btn-info { background: #17a2b8; color: white; }
        .btn-warning { background: #ffc107; color: black; }
        .btn-primary { background: #1E3A8A; color: white; }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }

        .panels-container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }

        .panel {
            background: white;
            padding: 20px;
            border-radius: 10px;
            border: 2px solid #1E3A8A;
        }

        .panel h3 {
            color: #1E3A8A;
            margin-bottom: 15px;
            text-align: center;
        }

        .status-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 10px;
        }

        .status-card {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #1E3A8A;
            text-align: center;
        }

        .status-card h4 {
            margin-bottom: 10px;
            color: #1E3A8A;
        }

        .status-card p {
            font-size: 1.2rem;
            font-weight: bold;
            margin: 0;
        }

        .device-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 10px;
        }

        .device-card {
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #dee2e6;
            text-align: center;
        }

        .device-card.status-green { border-left: 4px solid #28a745; }
        .device-card.status-yellow { border-left: 4px solid #ffc107; }
        .device-card.status-red { border-left: 4px solid #dc3545; }

        .network-diagram {
            text-align: center;
            margin: 20px 0;
        }

        .network-diagram img {
            max-width: 100%;
            border-radius: 10px;
            border: 2px solid #1E3A8A;
        }

        .charts-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }

        .chart-panel {
            background: white;
            padding: 20px;
            border-radius: 10px;
            border: 2px solid #1E3A8A;
        }

        .chart-panel h4 {
            color: #1E3A8A;
            margin-bottom: 15px;
            text-align: center;
        }

        .chart-container {
            position: relative;
            height: 300px;
            width: 100%;
        }

        .output-console {
            background: #2c3e50;
            color: #ecf0f1;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
            font-family: 'Courier New', monospace;
            min-height: 60px;
            border: 1px solid #1E3A8A;
        }

        .server-info {
            background: rgba(30, 58, 138, 0.1);
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
            text-align: center;
            font-size: 14px;
            color: #1E3A8A;
        }

        @media (max-width: 768px) {
            .panels-container {
                grid-template-columns: 1fr;
            }
            
            .charts-container {
                grid-template-columns: 1fr;
            }
            
            .chart-container {
                height: 250px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🎓 NUST BALOCHISTAN CAMPUS</h1>
            <h3>High Availability Network & SD-WAN Management System</h3>
            <p>Advanced Network Simulation with OSPF, HSRP, and SD-WAN Technologies</p>
            <div class="server-info">
                🖥️ Python Backend Server | Real-time Network Simulation | Live Diagrams
            </div>
        </div>

        <!-- Control Panel -->
        <div class="control-panel">
            <h3>🎮 NETWORK CONTROL PANEL</h3>
            
            <div class="dropdowns">
                <div class="dropdown-group">
                    <label for="building-select">🏫 SD-WAN Building:</label>
                    <select id="building-select">
                        <option value="NUST_Main_Campus">NUST Main Campus</option>
                        <option value="NUST_Admin_Block">NUST Admin Block</option>
                    </select>
                </div>
                
                <div class="dropdown-group">
                    <label for="connection-select">📡 SD-WAN Connection:</label>
                    <select id="connection-select">
                        <option value="Primary_ISP">Primary ISP</option>
                        <option value="Backup_ISP">Backup ISP</option>
                        <option value="MPLS">MPLS</option>
                    </select>
                </div>

                <div class="dropdown-group">
                    <label for="ha-device-select">🔧 HA Network Device:</label>
                    <select id="ha-device-select">
                        <option value="Router_Main">Main Router</option>
                        <option value="ISP_Primary">Primary ISP</option>
                        <option value="Core_Switch">Core Switch</option>
                    </select>
                </div>
            </div>
            
            <div class="buttons">
                <button class="btn btn-danger" onclick="simulateSdwanFailure()">🚨 SD-WAN Failure</button>
                <button class="btn btn-danger" onclick="simulateHaFailure()">🔧 HA Network Failure</button>
                <button class="btn btn-success" onclick="restoreAll()">✅ Restore All</button>
                <button class="btn btn-info" onclick="optimizeCosts()">💰 Optimize Costs</button>
                <button class="btn btn-warning" onclick="refreshDashboard()">🔄 Refresh</button>
                <button class="btn btn-primary" onclick="generateDiagram()">🎨 Network Diagram</button>
                <button class="btn btn-info" onclick="toggleLiveData()" id="liveDataBtn">📊 Live Data</button>
            </div>
            
            <div class="output-console" id="output-console">
                <!-- Output messages will appear here -->
            </div>
        </div>

        <!-- Main Panels -->
        <div class="panels-container">
            <!-- SD-WAN Status Panel -->
            <div class="panel">
                <h3>🌐 SD-WAN CAMPUS STATUS</h3>
                <div class="status-grid" id="sdwan-status">
                    <!-- SD-WAN status will be dynamically updated -->
                </div>
            </div>

            <!-- HA Network Status Panel -->
            <div class="panel">
                <h3>🔗 HIGH AVAILABILITY NETWORK</h3>
                <div class="device-grid" id="ha-devices">
                    <!-- HA devices will be dynamically updated -->
                </div>
            </div>
        </div>

        <!-- Network Diagram -->
        <div class="panel">
            <h3>🎨 NETWORK TOPOLOGY DIAGRAM</h3>
            <div class="network-diagram" id="network-diagram">
                <p>Click "Network Diagram" button to generate topology</p>
            </div>
        </div>

        <!-- Performance Metrics -->
        <div class="panel">
            <h3>📊 PERFORMANCE METRICS</h3>
            <div class="status-grid" id="performance-metrics">
                <!-- Performance metrics will be dynamically updated -->
            </div>

            <!-- Live Charts -->
            <div class="charts-container">
                <div class="chart-panel">
                    <h4>📈 Real-time Network Traffic</h4>
                    <div class="chart-container">
                        <canvas id="trafficChart"></canvas>
                    </div>
                </div>
                
                <div class="chart-panel">
                    <h4>⚡ Connection Status</h4>
                    <div class="chart-container">
                        <canvas id="statusChart"></canvas>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Chart variables
        let trafficChart, statusChart;
        let liveDataInterval;
        let isLiveDataEnabled = false;
        let performanceHistory = { traffic: [], timestamps: [] };

        // Initialize dashboard
        async function initializeDashboard() {
            console.log("Initializing NUST Network Dashboard...");
            await loadData();
            initializeCharts();
            startLiveData();
        }

        // Load initial data from backend
        async function loadData() {
            try {
                const response = await fetch('/api/data');
                const data = await response.json();
                
                updateSdwanStatus(data.campus_data);
                updateHaDevices(data.ha_devices);
                updatePerformanceMetrics(data.ha_performance, data.metrics);
                performanceHistory = data.performance_history;
                
            } catch (error) {
                console.error('Failed to load data:', error);
                document.getElementById('output-console').innerHTML = 
                    '<span style="color: #ff6b6b;">❌ Failed to load data from server</span>';
            }
        }

        // Initialize charts
        function initializeCharts() {
            // Traffic Chart
            const trafficCtx = document.getElementById('trafficChart');
            if (trafficCtx) {
                trafficChart = new Chart(trafficCtx, {
                    type: 'line',
                    data: {
                        labels: performanceHistory.timestamps.slice(-8),
                        datasets: [{
                            label: 'Network Traffic (Mbps)',
                            data: performanceHistory.traffic.slice(-8),
                            borderColor: '#1E3A8A',
                            backgroundColor: 'rgba(30, 58, 138, 0.1)',
                            borderWidth: 2,
                            fill: true,
                            tension: 0.4
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: {
                                beginAtZero: false,
                                min: 2000,
                                title: {
                                    display: true,
                                    text: 'Mbps'
                                }
                            }
                        }
                    }
                });
            }

            // Status Chart
            const statusCtx = document.getElementById('statusChart');
            if (statusCtx) {
                statusChart = new Chart(statusCtx, {
                    type: 'doughnut',
                    data: {
                        labels: ['Operational', 'Standby', 'Failed'],
                        datasets: [{
                            data: [7, 2, 0],
                            backgroundColor: ['#28a745', '#ffc107', '#dc3545']
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false
                    }
                });
            }
        }

        // Start live data simulation
        function startLiveData() {
            if (liveDataInterval) {
                clearInterval(liveDataInterval);
            }

            liveDataInterval = setInterval(async () => {
                if (isLiveDataEnabled) {
                    await updateLiveData();
                }
            }, 3000);
        }

        // Update live data
        async function updateLiveData() {
            try {
                const response = await fetch('/api/live');
                const liveData = await response.json();
                
                // Update traffic chart
                performanceHistory.traffic.push(liveData.traffic);
                performanceHistory.timestamps.push(liveData.timestamp);
                
                if (performanceHistory.traffic.length > 8) {
                    performanceHistory.traffic = performanceHistory.traffic.slice(-8);
                    performanceHistory.timestamps = performanceHistory.timestamps.slice(-8);
                }
                
                if (trafficChart) {
                    trafficChart.data.labels = performanceHistory.timestamps;
                    trafficChart.data.datasets[0].data = performanceHistory.traffic;
                    trafficChart.update();
                }
                
                // Update HA devices
                updateHaDevices(liveData.ha_devices);
                
            } catch (error) {
                console.error('Failed to update live data:', error);
            }
        }

        // Update SD-WAN status
        function updateSdwanStatus(campusData) {
            const sdwanGrid = document.getElementById('sdwan-status');
            if (!sdwanGrid) return;

            sdwanGrid.innerHTML = '';

            for (const [campusId, campus] of Object.entries(campusData)) {
                const activeLinks = Object.values(campus.links).filter(link => 
                    link.status === "🟢" || link.status === "🟡").length;
                const totalLinks = Object.keys(campus.links).length;

                sdwanGrid.innerHTML += `
                    <div class="status-card">
                        <h4>${campusId.replace('NUST_', '').replace('_', ' ')}</h4>
                        <p>${campus.traffic}</p>
                        <p>Links: ${activeLinks}/${totalLinks}</p>
                    </div>
                `;
            }
        }

        // Update HA devices
        function updateHaDevices(haDevices) {
            const haGrid = document.getElementById('ha-devices');
            if (!haGrid) return;

            haGrid.innerHTML = '';

            let operational = 0, standby = 0, failed = 0;

            for (const [device, status] of Object.entries(haDevices)) {
                let statusClass = 'status-green';
                if (status === '🟡') {
                    statusClass = 'status-yellow';
                    standby++;
                } else if (status === '🔴') {
                    statusClass = 'status-red';
                    failed++;
                } else {
                    operational++;
                }

                haGrid.innerHTML += `
                    <div class="device-card ${statusClass}">
                        <h4>${device.replace('_', ' ')}</h4>
                        <p style="font-size: 1.5rem;">${status}</p>
                    </div>
                `;
            }

            // Update status chart
            if (statusChart) {
                statusChart.data.datasets[0].data = [operational, standby, failed];
                statusChart.update();
            }
        }

        // Update performance metrics
        function updatePerformanceMetrics(haPerformance, metrics) {
            const metricsGrid = document.getElementById('performance-metrics');
            if (!metricsGrid) return;

            metricsGrid.innerHTML = '';

            const metricCards = [
                { title: "⏱️ Uptime", value: haPerformance.Uptime, bg: "#e8f5e8" },
                { title: "📦 Packet Loss", value: haPerformance.PacketLoss, bg: "#e8f4fd" },
                { title: "⚡ Latency", value: haPerformance.Latency, bg: "#fff3cd" },
                { title: "💰 Monthly Cost", value: `Rs.${metrics.monthlyCost.toLocaleString()}`, bg: "#f8d7da" },
                { title: "🎓 Students", value: metrics.studentsServed, bg: "#e6f7ff" },
                { title: "🔗 Tunnels", value: metrics.activeTunnels, bg: "#f0e6ff" }
            ];

            metricCards.forEach(metric => {
                metricsGrid.innerHTML += `
                    <div class="status-card" style="background: ${metric.bg};">
                        <h4>${metric.title}</h4>
                        <p>${metric.value}</p>
                    </div>
                `;
            });
        }

        // Control functions
        async function simulateSdwanFailure() {
            const building = document.getElementById('building-select').value;
            const connection = document.getElementById('connection-select').value;
            
            try {
                const response = await fetch('/api/simulate_failure', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ building, connection })
                });
                
                const result = await response.json();
                
                if (result.success) {
                    await loadData();
                    document.getElementById('output-console').innerHTML = 
                        `<span style="color: #ff6b6b;">🚨 SD-WAN Failure: ${connection} at ${building} - Auto failover activated!</span>`;
                }
            } catch (error) {
                document.getElementById('output-console').innerHTML = 
                    `<span style="color: #ff6b6b;">❌ Error: ${error.message}</span>`;
            }
        }

        async function simulateHaFailure() {
            const device = document.getElementById('ha-device-select').value;
            
            try {
                const response = await fetch('/api/simulate_ha_failure', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ device })
                });
                
                const result = await response.json();
                
                if (result.success) {
                    await loadData();
                    document.getElementById('output-console').innerHTML = 
                        `<span style="color: #ff6b6b;">🔧 HA Failure: ${device} - Redundancy activated!</span>`;
                }
            } catch (error) {
                document.getElementById('output-console').innerHTML = 
                    `<span style="color: #ff6b6b;">❌ Error: ${error.message}</span>`;
            }
        }

        async function restoreAll() {
            try {
                const response = await fetch('/api/restore', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    }
                });
                
                const result = await response.json();
                
                if (result.success) {
                    await loadData();
                    document.getElementById('output-console').innerHTML = 
                        `<span style="color: #51cf66;">✅ All systems restored to normal operation!</span>`;
                }
            } catch (error) {
                document.getElementById('output-console').innerHTML = 
                    `<span style="color: #ff6b6b;">❌ Error: ${error.message}</span>`;
            }
        }

        async function optimizeCosts() {
            try {
                const response = await fetch('/api/optimize', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    }
                });
                
                const result = await response.json();
                
                if (result.success) {
                    await loadData();
                    document.getElementById('output-console').innerHTML = 
                        `<span style="color: #339af0;">💰 Cost optimization applied! Savings: Rs.714,000/month</span>`;
                }
            } catch (error) {
                document.getElementById('output-console').innerHTML = 
                    `<span style="color: #ff6b6b;">❌ Error: ${error.message}</span>`;
            }
        }

        async function generateDiagram() {
            try {
                const response = await fetch('/api/diagram');
                const result = await response.json();
                
                if (result.diagram) {
                    document.getElementById('network-diagram').innerHTML = 
                        `<img src="data:image/png;base64,${result.diagram}" alt="Network Topology">`;
                    document.getElementById('output-console').innerHTML = 
                        `<span style="color: #51cf66;">🎨 Network topology diagram generated!</span>`;
                }
            } catch (error) {
                document.getElementById('output-console').innerHTML = 
                    `<span style="color: #ff6b6b;">❌ Error generating diagram: ${error.message}</span>`;
            }
        }

        function toggleLiveData() {
            isLiveDataEnabled = !isLiveDataEnabled;
            const button = document.getElementById('liveDataBtn');
            
            if (isLiveDataEnabled) {
                button.textContent = '⏸️ Pause Live Data';
                button.style.background = '#6c757d';
                document.getElementById('output-console').innerHTML = 
                    '<span style="color: #51cf66;">📊 Live data monitoring started!</span>';
            } else {
                button.textContent = '📊 Toggle Live Data';
                button.style.background = '#17a2b8';
                document.getElementById('output-console').innerHTML = 
                    '<span style="color: #ffd43b;">⏸️ Live data monitoring paused</span>';
            }
        }

        async function refreshDashboard() {
            await initializeDashboard();
            document.getElementById('output-console').innerHTML = 
                `<span style="color: #ffd43b;">🔄 Dashboard refreshed successfully!</span>`;
        }

        // Initialize when page loads
        document.addEventListener('DOMContentLoaded', function() {
            console.log("DOM loaded, initializing NUST Network Dashboard...");
            initializeDashboard();
        });
    </script>
</body>
</html>
'''

def run_server(port=8080):
    """Run the network management web server"""
    handler = NetworkHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"""
🎓 NUST Balochistan Campus Network Management System Started!

📍 Local Access: http://localhost:{port}
📍 Network Access: http://{get_local_ip()}:{port}

🏫 Features:
   • High Availability Network Simulation
   • SD-WAN Management
   • Real-time Network Diagrams
   • OSPF + HSRP + SD-WAN Technologies
   • Live Performance Monitoring
   • Interactive Failure Simulation

Press Ctrl+C to stop the server
        """)
        
        # Try to open browser automatically
        try:
            webbrowser.open(f'http://localhost:{port}')
        except:
            pass
            
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Server stopped by user")
            httpd.shutdown()

def get_local_ip():
    """Get local IP address"""
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

if __name__ == "__main__":
    import sys
    
    # Set port from command line argument or use default
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    
    # Check if port is available
    try:
        run_server(port)
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ Port {port} is already in use. Please use a different port:")
            print(f"   python {sys.argv[0]} <port>")
            sys.exit(1)
        else:
            raise