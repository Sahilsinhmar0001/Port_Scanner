from flask import Flask, render_template, request, jsonify
import port_scanner

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/scan', methods=['POST'])
def scan():
    data = request.json or {}
    target = data.get('target')
    if not target:
        return jsonify({'status': 'error', 'error': 'missing target'}), 400
    ports = data.get('ports', '1-1024')
    threads = int(data.get('threads', 100))
    timeout = float(data.get('timeout', 0.5))

    try:
        result = port_scanner.scan_target(target, ports, threads, timeout)
        return jsonify({'status': 'ok', 'open': result})
    except Exception as e:
        return jsonify({'status': 'error', 'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
