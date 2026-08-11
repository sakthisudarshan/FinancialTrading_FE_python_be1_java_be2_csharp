# FinancialTrading Python Frontend Flask Web Application
import json
import urllib.request
import urllib.error
from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

JAVA_BE1_URL = "http://localhost:8080/api/backend1"
CSHARP_BE2_URL = "http://localhost:5002/api/backend2"

def fetch_json(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Python-Frontend'})
        with urllib.request.urlopen(req, timeout=2) as response:
            if response.status == 200:
                data = json.loads(response.read().decode('utf-8'))
                return {"online": True, "data": data}
    except Exception as e:
        return {"online": False, "error": str(e)}
    return {"online": False, "error": "Unknown error"}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Quantitative Trading & Risk Analytics</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-dark: #080c14;
            --card-bg: rgba(15, 23, 42, 0.75);
            --border-color: rgba(255, 255, 255, 0.08);
            --accent-emerald: #10b981;
            --accent-indigo: #6366f1;
            --accent-cyan: #06b6d4;
            --accent-rose: #f43f5e;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Outfit', sans-serif;
            background-color: var(--bg-dark);
            color: var(--text-primary);
            min-height: 100vh;
            background-image: 
                radial-gradient(circle at 10% 20%, rgba(99, 102, 241, 0.15) 0%, transparent 40%),
                radial-gradient(circle at 90% 80%, rgba(16, 185, 129, 0.12) 0%, transparent 40%);
            background-attachment: fixed;
            padding-bottom: 40px;
        }

        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 40px;
            background: rgba(8, 12, 20, 0.85);
            backdrop-filter: blur(16px);
            border-bottom: 1px solid var(--border-color);
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .brand {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .brand-icon {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: linear-gradient(135deg, var(--accent-indigo), var(--accent-cyan));
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: 20px;
            box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
        }

        .brand-title {
            font-size: 20px;
            font-weight: 700;
            letter-spacing: -0.5px;
            background: linear-gradient(to right, #fff, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .system-badges {
            display: flex;
            gap: 12px;
        }

        .badge {
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--border-color);
        }

        .badge-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #64748b;
        }

        .badge-dot.active {
            background: var(--accent-emerald);
            box-shadow: 0 0 10px var(--accent-emerald);
        }

        .container {
            max-width: 1350px;
            margin: 30px auto;
            padding: 0 20px;
            display: grid;
            grid-template-columns: repeat(12, 1fr);
            gap: 24px;
        }

        .glass-card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }

        .glass-card:hover {
            border-color: rgba(99, 102, 241, 0.3);
        }

        .col-12 { grid-column: span 12; }
        .col-8 { grid-column: span 8; }
        .col-4 { grid-column: span 4; }
        .col-6 { grid-column: span 6; }

        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }

        .card-title {
            font-size: 18px;
            font-weight: 600;
            color: #f1f5f9;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .kpi-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
            margin-bottom: 24px;
        }

        .kpi-box {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 18px;
        }

        .kpi-label {
            font-size: 12px;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 6px;
        }

        .kpi-val {
            font-size: 24px;
            font-weight: 700;
            font-family: 'JetBrains Mono', monospace;
            color: var(--text-primary);
        }

        .kpi-trend {
            font-size: 12px;
            margin-top: 4px;
            color: var(--accent-emerald);
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .table-custom {
            width: 100%;
            border-collapse: collapse;
            font-family: 'JetBrains Mono', monospace;
            font-size: 13px;
        }

        .table-custom th {
            text-align: left;
            padding: 12px 14px;
            color: var(--text-secondary);
            border-bottom: 1px solid var(--border-color);
            font-family: 'Outfit', sans-serif;
            font-weight: 600;
        }

        .table-custom td {
            padding: 14px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.03);
        }

        .table-custom tr:hover td {
            background: rgba(255, 255, 255, 0.02);
        }

        .tag-buy { color: var(--accent-emerald); font-weight: 700; }
        .tag-sell { color: var(--accent-rose); font-weight: 700; }

        .btn-action {
            background: linear-gradient(135deg, var(--accent-indigo), var(--accent-cyan));
            color: #fff;
            border: none;
            padding: 12px 24px;
            border-radius: 10px;
            font-weight: 600;
            font-size: 14px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
            transition: all 0.2s ease;
        }

        .btn-action:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.5);
        }

        .log-box {
            background: #04070d;
            border-radius: 10px;
            padding: 16px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 12px;
            color: #38bdf8;
            height: 180px;
            overflow-y: auto;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        .log-entry {
            margin-bottom: 6px;
            line-height: 1.5;
        }
    </style>
</head>
<body>
    <header>
        <div class="brand">
            <div class="brand-icon">⚡</div>
            <div>
                <div class="brand-title">FinancialTrading Risk & AI Analytics</div>
                <div style="font-size: 12px; color: var(--text-secondary);">Multi-Language Triplet Architecture (Python FE + Java BE1 + C# BE2)</div>
            </div>
        </div>
        <div class="system-badges">
            <div class="badge">
                <div class="badge-dot active"></div>
                Frontend: Python 3.12 (Flask)
            </div>
            <div class="badge" id="badge-be1">
                <div class="badge-dot" id="dot-be1"></div>
                Backend 1: Java 21
            </div>
            <div class="badge" id="badge-be2">
                <div class="badge-dot" id="dot-be2"></div>
                Backend 2: C# .NET 8.0
            </div>
        </div>
    </header>

    <div class="container">
        <!-- Top Metrics -->
        <div class="col-12 glass-card">
            <div class="card-header">
                <div class="card-title">🚀 Portfolio & High-Frequency Quant Metrics</div>
                <button class="btn-action" onclick="executeTrade()">⚡ Simulate Quant Algorithmic Trade</button>
            </div>
            <div class="kpi-grid">
                <div class="kpi-box">
                    <div class="kpi-label">Total Portfolio Value</div>
                    <div class="kpi-val">$4,850,290.50</div>
                    <div class="kpi-trend">↑ +2.4% Today</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-label">Java BE1 Engine Throughput</div>
                    <div class="kpi-val" id="val-tps">14,200 TPS</div>
                    <div class="kpi-trend" style="color: #38bdf8;">Latency: 1.2 ms</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-label">C# BE2 Monte Carlo VaR</div>
                    <div class="kpi-val" id="val-var">$124,500.00</div>
                    <div class="kpi-trend" style="color: #a78bfa;">99.5% Confidence</div>
                </div>
                <div class="kpi-box">
                    <div class="kpi-label">AI Execution Strategy</div>
                    <div class="kpi-val" style="color: var(--accent-emerald);">TWAP / VWAP</div>
                    <div class="kpi-trend">Optimal Routing</div>
                </div>
            </div>
        </div>

        <!-- Order Book & Microservices Status -->
        <div class="col-8 glass-card">
            <div class="card-header">
                <div class="card-title">📊 Live Market Execution Stream</div>
            </div>
            <table class="table-custom">
                <thead>
                    <tr>
                        <th>Time</th>
                        <th>Symbol</th>
                        <th>Side</th>
                        <th>Qty</th>
                        <th>Price</th>
                        <th>Engine</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody id="order-table-body">
                    <tr>
                        <td>19:20:15.102</td>
                        <td>NVDA</td>
                        <td class="tag-buy">BUY</td>
                        <td>1,500</td>
                        <td>$128.45</td>
                        <td>Java BE1</td>
                        <td style="color: var(--accent-emerald);">FILLED</td>
                    </tr>
                    <tr>
                        <td>19:20:14.881</td>
                        <td>AAPL</td>
                        <td class="tag-sell">SELL</td>
                        <td>3,000</td>
                        <td>$224.10</td>
                        <td>C# BE2</td>
                        <td style="color: var(--accent-emerald);">FILLED</td>
                    </tr>
                    <tr>
                        <td>19:20:13.410</td>
                        <td>MSFT</td>
                        <td class="tag-buy">BUY</td>
                        <td>800</td>
                        <td>$448.20</td>
                        <td>Java BE1</td>
                        <td style="color: var(--accent-emerald);">FILLED</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <!-- Backend Microservices Monitor -->
        <div class="col-4 glass-card">
            <div class="card-header">
                <div class="card-title">🖥️ Microservice Health</div>
                <button style="background: none; border: none; color: var(--accent-indigo); font-weight: 600; cursor: pointer;" onclick="checkStatus()">Refresh</button>
            </div>

            <div style="margin-bottom: 16px; padding: 14px; background: rgba(255,255,255,0.03); border-radius: 10px;">
                <div style="font-size: 14px; font-weight: 600;">Java 21 Backend 1</div>
                <div style="font-size: 12px; color: var(--text-secondary); margin-top: 4px;">REST: http://localhost:8080/api/backend1</div>
                <div id="be1-details" style="font-family: 'JetBrains Mono'; font-size: 11px; color: var(--accent-emerald); margin-top: 6px;">Checking status...</div>
            </div>

            <div style="padding: 14px; background: rgba(255,255,255,0.03); border-radius: 10px;">
                <div style="font-size: 14px; font-weight: 600;">C# .NET 8.0 Backend 2</div>
                <div style="font-size: 12px; color: var(--text-secondary); margin-top: 4px;">REST: http://localhost:5002/api/backend2</div>
                <div id="be2-details" style="font-family: 'JetBrains Mono'; font-size: 11px; color: var(--accent-emerald); margin-top: 6px;">Checking status...</div>
            </div>
        </div>

        <!-- System Activity Console -->
        <div class="col-12 glass-card">
            <div class="card-header">
                <div class="card-title">📜 Real-Time System Log Telemetry</div>
            </div>
            <div class="log-box" id="log-box">
                <div class="log-entry">[INFO] [Python Frontend] Initialized Flask server at http://localhost:5000</div>
                <div class="log-entry">[INFO] [System] Multi-service architecture loaded successfully.</div>
            </div>
        </div>
    </div>

    <script>
        function logMsg(msg) {
            const box = document.getElementById('log-box');
            const timeStr = new Date().toLocaleTimeString();
            box.innerHTML += `<div class="log-entry">[${timeStr}] ${msg}</div>`;
            box.scrollTop = box.scrollHeight;
        }

        async function checkStatus() {
            try {
                const res = await fetch('/api/status');
                const data = await res.json();

                // BE1
                const dot1 = document.getElementById('dot-be1');
                const det1 = document.getElementById('be1-details');
                if (data.be1.online) {
                    dot1.classList.add('active');
                    det1.innerHTML = `ONLINE | ${data.be1.data.role} | Lang: ${data.be1.data.lang}`;
                } else {
                    dot1.classList.remove('active');
                    det1.innerHTML = `<span style="color: var(--accent-rose);">OFFLINE (${data.be1.error || 'Connection Failed'})</span>`;
                }

                // BE2
                const dot2 = document.getElementById('dot-be2');
                const det2 = document.getElementById('be2-details');
                if (data.be2.online) {
                    dot2.classList.add('active');
                    det2.innerHTML = `ONLINE | Engine: ${data.be2.data.quant_engine} | VaR: $${data.be2.data.var_usd}`;
                } else {
                    dot2.classList.remove('active');
                    det2.innerHTML = `<span style="color: var(--accent-rose);">OFFLINE (${data.be2.error || 'Connection Failed'})</span>`;
                }

                logMsg(`Health check polled. Java BE1: ${data.be1.online ? 'ONLINE' : 'OFFLINE'}, C# BE2: ${data.be2.online ? 'ONLINE' : 'OFFLINE'}`);
            } catch (err) {
                logMsg(`[ERROR] Health check fetch error: ${err}`);
            }
        }

        async function executeTrade() {
            logMsg("Sending order request to Python Frontend API gateway...");
            try {
                const res = await fetch('/api/trade');
                const result = await res.json();
                
                const table = document.getElementById('order-table-body');
                const newRow = document.createElement('tr');
                const timeStr = new Date().toLocaleTimeString() + '.' + Math.floor(Math.random() * 900 + 100);
                
                newRow.innerHTML = `
                    <td>${timeStr}</td>
                    <td>${result.symbol}</td>
                    <td class="${result.side === 'BUY' ? 'tag-buy' : 'tag-sell'}">${result.side}</td>
                    <td>${result.qty.toLocaleString()}</td>
                    <td>$${result.price.toFixed(2)}</td>
                    <td>${result.engine}</td>
                    <td style="color: var(--accent-emerald);">EXECUTED</td>
                `;
                table.insertBefore(newRow, table.firstChild);
                logMsg(`Trade Executed! Symbol: ${result.symbol}, Side: ${result.side}, Qty: ${result.qty}, Price: $${result.price}`);
            } catch (err) {
                logMsg(`[ERROR] Trade execution failed: ${err}`);
            }
        }

        // Poll status every 5 seconds
        checkStatus();
        setInterval(checkStatus, 5000);
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/status')
def status():
    be1 = fetch_json(JAVA_BE1_URL)
    be2 = fetch_json(CSHARP_BE2_URL)
    return jsonify({
        "frontend": {"domain": "FinancialTrading", "role": "frontend", "lang": "Python 3.12"},
        "be1": be1,
        "be2": be2
    })

@app.route('/api/trade')
def trade():
    import random
    symbols = ['NVDA', 'AAPL', 'MSFT', 'TSLA', 'AMZN', 'GOOGL']
    sides = ['BUY', 'SELL']
    engines = ['Java BE1', 'C# BE2']
    return jsonify({
        "symbol": random.choice(symbols),
        "side": random.choice(sides),
        "qty": random.randint(100, 2500),
        "price": round(random.uniform(100, 500), 2),
        "engine": random.choice(engines)
    })

def main():
    print("Starting FinancialTrading Python Frontend Flask Server on http://localhost:5000 ...")
    app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == '__main__':
    main()
