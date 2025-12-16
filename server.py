from flask import Flask, request, jsonify
import threading
import time
import random

app = Flask(__name__)

# cotações iniciais (em relação ao USD)
rates = {
    "USD": 1.0,
    "BRL": 4.95,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 149.50,
    "CAD": 1.36,
    "AUD": 1.53,
    "CHF": 0.88,
    "CNY": 7.24,
    "MXN": 17.12,
}

lock = threading.Lock()
running = True


def update_rates():
    """Atualiza periodicamente as cotações (simulação)"""
    while running:
        time.sleep(5)
        with lock:
            for currency in rates:
                if currency != "USD":
                    variation = random.uniform(-0.01, 0.01)
                    rates[currency] *= 1 + variation


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de verificação de status"""
    return jsonify({"status": "ok"})


@app.route("/rates", methods=["GET"])
def list_rates():
    """Lista todas as moedas em relação a uma base"""
    base = request.args.get("base", "USD").upper()

    with lock:
        if base not in rates:
            return jsonify({"error": "Moeda base não encontrada"}), 400

        base_rate = rates[base]
        result = {
            currency: round(rate / base_rate, 4)
            for currency, rate in rates.items()
        }

    return jsonify({
        "base": base,
        "rates": result
    })


@app.route("/rate", methods=["GET"])
def rate():
    """Retorna a taxa de câmbio entre duas moedas"""
    origin = request.args.get("origin", "").upper()
    destination = request.args.get("destination", "").upper()

    with lock:
        if origin not in rates or destination not in rates:
            return jsonify({"error": "Moeda inválida"}), 400

        value = rates[destination] / rates[origin]

    return jsonify({
        "origin": origin,
        "destination": destination,
        "rate": round(value, 4)
    })


@app.route("/convert", methods=["GET"])
def convert_currency():
    """Converte um valor entre moedas"""
    origin = request.args.get("origin", "").upper()
    destination = request.args.get("destination", "").upper()
    amount = request.args.get("amount", "")

    try:
        amount = float(amount)
    except ValueError:
        return jsonify({"error": "Valor inválido"}), 400

    with lock:
        if origin not in rates or destination not in rates:
            return jsonify({"error": "Moeda inválida"}), 400

        rate = rates[destination] / rates[origin]
        converted = amount * rate

    return jsonify({
        "origin": origin,
        "destination": destination,
        "original_value": amount,
        "converted_value": round(converted, 2)
    })


if __name__ == "__main__":
    updater = threading.Thread(target=update_rates, daemon=True)
    updater.start()

    print("[SERVIDOR] Servidor HTTP de cotações iniciado na porta 15000")
    app.run(host="0.0.0.0", port=15000)
