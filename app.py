from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart City Training Lab</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            background: linear-gradient(to right, #020617, #0f172a, #082f49);
            color: white;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 40px;
            border-bottom: 1px solid #334155;
            background: rgba(2, 6, 23, 0.9);
            position: sticky;
            top: 0;
        }

        nav h1 {
            font-size: 28px;
            color: #22d3ee;
        }

        nav ul {
            display: flex;
            gap: 25px;
            list-style: none;
        }

        nav a {
            text-decoration: none;
            color: white;
            transition: 0.3s;
        }

        nav a:hover {
            color: #22d3ee;
        }

        .hero {
            padding: 80px 40px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 40px;
            align-items: center;
        }

        .hero-text h2 {
            font-size: 50px;
            margin-bottom: 20px;
        }

        .hero-text span {
            color: #22d3ee;
        }

        .hero-text p {
            color: #cbd5e1;
            line-height: 1.8;
            margin-bottom: 30px;
        }

        .btn {
            padding: 14px 28px;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            font-size: 16px;
            margin-right: 10px;
        }

        .primary {
            background: #06b6d4;
            color: white;
        }

        .secondary {
            background: transparent;
            border: 1px solid #64748b;
            color: white;
        }

        .dashboard {
            background: rgba(15, 23, 42, 0.8);
            padding: 30px;
            border-radius: 20px;
            border: 1px solid #334155;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
        }

        .card {
            background: #1e293b;
            padding: 20px;
            border-radius: 15px;
        }

        .card h3 {
            margin-top: 10px;
            font-size: 30px;
        }

        .section {
            padding: 60px 40px;
        }

        .section-title {
            text-align: center;
            margin-bottom: 40px;
        }

        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 25px;
        }

        .feature-card {
            background: rgba(15, 23, 42, 0.8);
            padding: 30px;
            border-radius: 20px;
            border: 1px solid #334155;
            transition: 0.3s;
        }

        .feature-card:hover {
            transform: translateY(-5px);
            border-color: #22d3ee;
        }

        .feature-card h3 {
            margin: 15px 0;
            color: #22d3ee;
        }

        .analytics {
            background: rgba(15, 23, 42, 0.8);
            padding: 40px;
            border-radius: 20px;
        }

        .progress {
            margin-bottom: 25px;
        }

        .progress-bar {
            width: 100%;
            height: 12px;
            background: #334155;
            border-radius: 20px;
            overflow: hidden;
        }

        .fill {
            height: 100%;
            background: #22d3ee;
        }

        footer {
            padding: 40px;
            border-top: 1px solid #334155;
            text-align: center;
            color: #94a3b8;
        }

    </style>
</head>
<body>

    <nav>
        <h1>Smart City Lab</h1>

        <ul>
            <li><a href="#features">Features</a></li>
            <li><a href="#dashboard">Dashboard</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
    </nav>

    <section class="hero">
        <div class="hero-text">
            <h2>AI & IoT <span>Smart City</span> Training Platform</h2>

            <p>
                A modern AI-powered offline smart city laboratory for TVET institutions.
                Learn embedded systems, IoT, automation, and intelligent monitoring systems.
            </p>

            <button class="btn primary">Explore Platform</button>
            <button class="btn secondary">View Dashboard</button>
        </div>

        <div class="dashboard">
            <div class="stats">
                <div class="card">
                    <p>Temperature</p>
                    <h3>28°C</h3>
                </div>

                <div class="card">
                    <p>Water Level</p>
                    <h3>76%</h3>
                </div>

                <div class="card">
                    <p>Connected Devices</p>
                    <h3>24</h3>
                </div>

                <div class="card">
                    <p>AI Status</p>
                    <h3 style="color:#4ade80;">Online</h3>
                </div>
            </div>
        </div>
    </section>

    <section class="section" id="features">
        <div class="section-title">
            <h2>Platform Features</h2>
        </div>

        <div class="features">
            <div class="feature-card">
                <h3>IoT Devices</h3>
                <p>Monitor ESP32, Arduino, Raspberry Pi, and smart sensors.</p>
            </div>

            <div class="feature-card">
                <h3>AI Tutor</h3>
                <p>Offline AI assistant for debugging and programming guidance.</p>
            </div>

            <div class="feature-card">
                <h3>Smart Simulator</h3>
                <p>Simulate smart traffic systems and smart agriculture automation.</p>
            </div>

            <div class="feature-card">
                <h3>Real-Time Monitoring</h3>
                <p>Track live sensor data and smart city analytics.</p>
            </div>
        </div>
    </section>

    <section class="section" id="dashboard">
        <div class="section-title">
            <h2>Smart City Analytics</h2>
        </div>

        <div class="analytics">
            <div class="progress">
                <p>Energy Usage - 82%</p>
                <div class="progress-bar">
                    <div class="fill" style="width:82%;"></div>
                </div>
            </div>

            <div class="progress">
                <p>Water Management - 65%</p>
                <div class="progress-bar">
                    <div class="fill" style="width:65%;"></div>
                </div>
            </div>

            <div class="progress">
                <p>Traffic Optimization - 91%</p>
                <div class="progress-bar">
                    <div class="fill" style="width:91%;"></div>
                </div>
            </div>
        </div>
    </section>

    <footer id="contact">
        <h2>Smart City Training Laboratory</h2>
        <p>Development of a Smart City Training Laboratory for TVET 
Institutions in Rwanda</p>

        <br>

        <p>Developed by:</p>
        <p>SHYAKA Vincent | IRAGUHA Philia Daniella | UHAGAZE Regis</p>
    </footer>

</body>
</html>
"""


@app.route('/')
def home():
    return render_template_string(HTML)


if __name__ == '__main__':
     app.run(debug=True) 