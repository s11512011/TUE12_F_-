動物對對對 - 已整理資料夾版本

資料夾結構：
animal_game/
  app.py
  index.html
  requirements.txt
  Procfile
  README.txt
  assets/
    0.jpg 至 16.jpg
    background.png
    card-back.jpg

Render 部署設定（若整個 animal_game 資料夾放在 GitHub 專案根目錄）：
Root Directory: animal_game
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app

如果你把 animal_game 資料夾「裡面的所有檔案」直接放在 GitHub 專案根目錄，
Root Directory 請留白，Build Command 與 Start Command 不變。

本機執行：
python -m pip install -r requirements.txt
python app.py
然後開啟 http://127.0.0.1:8000

這份來源的卡牌配置是 34 張：15 種動物各 2 張，以及兩種功能卡各 2 張。
