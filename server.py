import os
import sys
import threading
import subprocess
from flask import Flask, request, jsonify, send_file, render_template_string

app = Flask(__name__)

state = {
    "running": False,
    "logs": "Ready. Settings daal kar Start dabao.\n",
    "done": False,
}
lock = threading.Lock()

HTML = """
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>SITAL Guest Gen</title>
  <style>
    body { background: #0d1117; color: #e6edf3; font-family: sans-serif; padding: 16px; max-width: 600px; margin: auto; }
    h2 { color: #58a6ff; text-align: center; }
    label { display: block; margin-top: 10px; font-size: 14px; color: #8b949e; }
    input, select { width: 100%; padding: 10px; margin-top: 4px; border-radius: 8px; border: 1px solid #30363d; background: #161b22; color: #fff; box-sizing: border-box; }
    button { width: 100%; padding: 12px; margin-top: 16px; border: none; border-radius: 8px; background: #238636; color: #fff; font-size: 16px; font-weight: bold; cursor: pointer; }
    button:disabled { background: #484f58; }
    .downloads { display: flex; gap: 8px; margin-top: 12px; flex-wrap: wrap; }
    .downloads a { flex: 1; text-align: center; padding: 10px; background: #1f6feb; color: #fff; text-decoration: none; border-radius: 8px; font-size: 13px; font-weight: bold; }
    pre { background: #010409; border: 1px solid #30363d; padding: 12px; border-radius: 8px; height: 320px; overflow-y: auto; font-size: 12px; white-space: pre-wrap; margin-top: 16px; }
  </style>
</head>
<body>
  <h2>⚡ SITAL GUEST GEN OB56 ⚡</h2>

  <label>How many accounts?</label>
  <input id="count" type="number" value="10" min="1" max="100">

  <label>Region</label>
  <select id="region">
    <option value="IND">IND</option>
    <option value="BD">BD</option>
    <option value="SG">SG</option>
    <option value="ID">ID</option>
    <option value="ME">ME</option>
    <option value="PK">PK</option>
  </select>

  <label>Name Prefix</label>
  <input id="prefix" type="text" value="SITAL">

  <label>Active Mode (Only IND)</label>
  <select id="active">
    <option value="Y">Yes (Y)</option>
    <option value="n">No (n)</option>
  </select>

  <button id="btn" onclick="startGen()">🚀 Start Generating</button>

  <div class="downloads">
    <a href="/download/account.txt">⬇ account.txt</a>
    <a href="/download/account.json">⬇ account.json</a>
    <a href="/download/SITAL.json">⬇ SITAL.json</a>
  </div>

  <pre id="logs">Loading...</pre>

  <script>
    async function startGen() {
      const res = await fetch('/start', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          count: document.getElementById('count').value,
          region: document.getElementById('region').value,
          prefix: document.getElementById('prefix').value,
          active: document.getElementById('active').value
        })
      });
      const data = await res.json();
      if (!res.ok) alert(data.error);
      poll();
    }

    async function poll() {
      const res = await fetch('/status');
      const data = await res.json();
      const logBox = document.getElementById('logs');
      logBox.textContent = data.logs;
      logBox.scrollTop = logBox.scrollHeight;
      document.getElementById('btn').disabled = data.running;
      document.getElementById('btn').textContent = data.running ? '⏳ Running...' : '🚀 Start Generating';
    }

    setInterval(poll, 2000);
    poll();
  </script>
</body>
</html>
"""

def run_script(count, region, prefix, active):
    try:
        proc = subprocess.Popen(
            [sys.executable, "-u", "app.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        inputs = f"{count}\n{region}\n{prefix}\n{active}\n"
        proc.stdin.write(inputs)
        proc.stdin.flush()
        proc.stdin.close()

        for line in proc.stdout:
            with lock:
                state["logs"] += line

        proc.wait()
    except Exception as e:
        with lock:
            state["logs"] += f"\n❌ Error: {e}\n"
    finally:
        with lock:
            state["running"] = False
            state["done"] = True

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/start", methods=["POST"])
def start():
    with lock:
        if state["running"]:
            return jsonify({"error": "Already running!"}), 400
        data = request.get_json() or {}
        count = str(data.get("count", "10")).strip()
        region = str(data.get("region", "IND")).strip()
        prefix = str(data.get("prefix", "SITAL")).strip()
        active = str(data.get("active", "Y")).strip()

        state["running"] = True
        state["done"] = False
        state["logs"] = f"Starting: count={count}, region={region}, prefix={prefix}, active={active}\n\n"

    threading.Thread(target=run_script, args=(count, region, prefix, active), daemon=True).start()
    return jsonify({"status": "started"})

@app.route("/status")
def status():
    with lock:
        return jsonify(state)

@app.route("/download/<filename>")
def download(filename):
    allowed = {"account.txt", "account.json", "SITAL.json"}
    if filename not in allowed:
        return "Not allowed", 403
    if not os.path.exists(filename):
        return f"{filename} abhi tak generate nahi hui hai. Pehle Start dabao.", 404
    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
