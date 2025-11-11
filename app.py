from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# ================= TUGAS 1: KALKULATOR LOGIKA =================
def logic_calc(a, b, op):
    a = int(a)
    b = int(b)
    if op == "AND":
        return a and b
    elif op == "OR":
        return a or b
    elif op == "XOR":
        return a ^ b

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tugas1", methods=["GET", "POST"])
def tugas1():
    result = None
    if request.method == "POST":
        a = request.form["a"]
        b = request.form["b"]
        op = request.form["op"]
        result = logic_calc(a, b, op)
    return render_template("tugas1.html", result=result)

# ================= TUGAS 2: PREDIKSI KATA BIDIRECTIONAL =================
from collections import defaultdict, Counter

def build_bigram_model(kalimat):
    words = kalimat.split()
    forward = defaultdict(list)
    backward = defaultdict(list)

    for i in range(len(words)-1):
        forward[words[i]].append(words[i+1])   # arah maju
        backward[words[i+1]].append(words[i])  # arah mundur

    return forward, backward

def most_frequent(lst):
    return Counter(lst).most_common(1)[0][0] if lst else "Tidak ditemukan"


@app.route("/tugas2", methods=["GET", "POST"])
def tugas2():
    pred_forward = None
    pred_backward = None

    if request.method == "POST":
        kalimat = request.form["kalimat"].lower()
        forward, backward = build_bigram_model(kalimat)

        kata = kalimat.split()
        target = kata[-1]  # fokus prediksi dari kata terakhir

        # Prediksi forward (kata setelah target)
        pred_forward = most_frequent(forward[target])

        # Prediksi backward (kata sebelum target)
        pred_backward = most_frequent(backward[target])

    return render_template("tugas2.html", forward=pred_forward, backward=pred_backward)



# ================= TUGAS 3: PREDIKSI SAHAM =================
@app.route("/tugas3", methods=["GET", "POST"])
def tugas3():
    prediksi = None

    if request.method == "POST":
        harga = float(request.form["harga"])
        bunga = float(request.form["bunga"])
        emas = float(request.form["emas"])
        indeks = float(request.form["indeks"])

        # MODEL SEDERHANA: Kombinasi Weighted Factor
        prediksi = (harga * 0.6) + (emas * 0.15) + (indeks * 0.15) - (bunga * 0.1)

    return render_template("tugas3.html", prediksi=prediksi)

if __name__ == "__main__":
    app.run(debug=True)
