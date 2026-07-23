"""
One-time setup — run this first!
python setup.py
"""
import subprocess, sys

def pip(pkg):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])

print("📦 Installing dependencies...")
for p in ["textblob", "nltk", "streamlit"]:
    print(f"  → {p}")
    pip(p)

print("\n📥 Downloading NLP corpora...")
import nltk
for corpus in ["punkt", "stopwords", "averaged_perceptron_tagger"]:
    nltk.download(corpus, quiet=True)

subprocess.run([sys.executable, "-m", "textblob.download_corpora"], capture_output=True)

print("""
✅ Setup complete! Run any of:

  python main.py             → CLI interactive mode
  python main.py --demo      → Quick 5-sample demo
  python main.py --gui       → Tkinter desktop app
  python main.py --web       → Streamlit web app
  streamlit run streamlit_app.py
""")