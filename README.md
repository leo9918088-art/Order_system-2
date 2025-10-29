簡易點餐系統 (Flask)
=====================

內容：
- app.py: 主程式 (Flask)
- templates/: HTML 模板
- static/: CSS
- generate_qr.py: 在本機偵測本機 IP 並產生 qr.png 指向 http://<local-ip>:5000
- README.md: 使用說明

使用方法：
1. 安裝必要套件：
   pip install flask flask-session qrcode pillow netifaces

2. 在電腦（與手機同一 Wi‑Fi）上啟動應用程式：
   python app.py

   預設會在 0.0.0.0:5000 啟動（你可以在電腦瀏覽器開啟 http://localhost:5000 查看）

3. 產生 QR code（在同一台電腦上執行）：
   python generate_qr.py
   會輸出 qr.png，掃描後會導到 http://<your-local-ip>:5000/

範例：如果你的電腦 IP 為 192.168.1.55，掃描後會開啟 http://192.168.1.55:5000/