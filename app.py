from flask import Flask, render_template, request, redirect, url_for
import os
import pandas as pd
import plotly.express as px
import openai  # optional, untuk AI

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# API key openai (opsional)
# openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('file')
    if not f:
        return redirect(url_for('home'))

    filename = f.filename
    path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    f.save(path)

    # Jika CSV -> buat grafik (Plotly)
    if filename.lower().endswith('.csv'):
        df = pd.read_csv(path)
        # asumsikan kolom: Date,Inflasi,SukuBunga,CadanganDevisa,Transaksi
        # ubah sesuai dataset mu
        # garis: Inflasi & SukuBunga (melt atau dua grafik)
        fig1 = px.line(df, x=df.columns[0], y=df.columns[1], title='Tren ' + df.columns[1])
        fig2 = px.line(df, x=df.columns[0], y=df.columns[2], title='Tren ' + df.columns[2])
        fig3 = px.bar(df, x=df.columns[0], y=df.columns[3], title=df.columns[3])
        charts_html = fig1.to_html(full_html=False) + fig2.to_html(full_html=False) + fig3.to_html(full_html=False)
        return render_template('dashboard.html', charts=charts_html, summary=None, insights=None)

    # Jika TXT -> kirim ke AI untuk ringkas (contoh sederhana)
    elif filename.lower().endswith('.txt'):
        with open(path, 'r', encoding='utf-8') as fh:
            text = fh.read()
        prompt = f"Ringkas dan jelaskan isi laporan ini secara singkat untuk manajemen Bank Indonesia:\n\n{text}"
        # contoh dummy (supaya tidak tergantung API)
        summary = "Contoh ringkasan: laporan membahas kenaikan inflasi dan rekomendasi meninjau kebijakan suku bunga."
        insights = [
            "Inflasi meningkat 0.x% — pantau komoditas makanan",
            "Pertimbangkan komunikasi kebijakan moneter lebih jelas"
        ]
        # Bila mau panggil OpenAI:
        # resp = openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=[{"role":"user","content":prompt}])
        # summary = resp['choices'][0]['message']['content']
        return render_template('dashboard.html', charts=None, summary=summary, insights=insights)

    else:
        return "Tipe file tidak didukung", 400

@app.route('/dashboard')
def dashboard():
    # kosong / beranda dashboard
    return render_template('dashboard.html', charts=None, summary=None, insights=None)

if __name__ == '__main__':
    app.run(debug=True)
