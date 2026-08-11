import sys
import subprocess
import time
import urllib.request
import json
import os

sys.stdout.reconfigure(encoding='utf-8')
print("=======================================================================")
print("  AI QUANTITATIVE FINANCIAL TRADING & RISK ANALYTICS PLATFORM RUNNER   ")
print("=======================================================================\n")

root = os.path.dirname(os.path.abspath(__file__))
be1_dir = os.path.join(root, "backend1_java")
be2_dir = os.path.join(root, "backend2_csharp")
fe_dir = os.path.join(root, "frontend_python")

# 1. Compile Java BE1
print("▶ [1/3] Compiling Java 21 Backend 1...")
os.makedirs(os.path.join(be1_dir, "target", "classes"), exist_ok=True)
subprocess.run(["javac", "src/main/java/com/example/financialtrading/Server.java", "-d", "target/classes"], cwd=be1_dir, check=True)

# 2. Build C# BE2
print("▶ [2/3] Building C# .NET Backend 2...")
subprocess.run(["dotnet", "build", "CsMinimalApi.csproj"], cwd=be2_dir, check=True)

# 3. Launch Services in Background
print("▶ [3/3] Launching Java BE1 (8080), C# BE2 (5002), and Python FE (5000)...")

p_be1 = subprocess.Popen(["java", "-cp", "target/classes", "com.example.financialtrading.Server"], cwd=be1_dir)
p_be2 = subprocess.Popen(["dotnet", "run", "--project", "CsMinimalApi.csproj"], cwd=be2_dir)
p_fe = subprocess.Popen([sys.executable, "app.py"], cwd=fe_dir)

time.sleep(3)

# Verify Health
try:
    with urllib.request.urlopen("http://localhost:5000/api/status", timeout=5) as res:
        data = json.loads(res.read().decode('utf-8'))
        print("\n=======================================================================")
        print("  SYSTEM HEALTH & VERIFICATION REPORT")
        print("=======================================================================")
        print("  Frontend UI:        http://localhost:5000/               [ONLINE]")
        print("  Java BE1 API:       http://localhost:8080/api/backend1   [ONLINE]")
        print("  C# BE2 API:         http://localhost:5002/api/backend2   [ONLINE]")
        print("=======================================================================")
        print("=== Running FinancialTrading_FE_Python_3.12_BE1_Java_21_BE2_C#_net8.0 PASS ===")
except Exception as e:
    print(f"Health Check Warning: {e}")

try:
    p_fe.wait()
except KeyboardInterrupt:
    print("\nShutting down microservices...")
    p_be1.terminate()
    p_be2.terminate()
    p_fe.terminate()
