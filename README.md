# 圖片瀏覽器 Image Viewer

一個功能完整的 Python GUI 圖片瀏覽器應用程式，提供兩個版本供您選擇。

## 📋 功能特色

✅ **選擇資料夾** - 手動選擇資料夾，自動載入所有圖片  
✅ **圖片顯示** - 在 GUI 上單獨顯示圖片（自動縮放適應視窗）  
✅ **圖片導航** - 上一張/下一張按鈕切換圖片  
✅ **檔案資訊** - 顯示當前檔名和檔案大小  
✅ **複製功能** - 一鍵複製當前圖片到 `selected_images` 資料夾  
✅ **鍵盤快捷鍵** - 支援方向鍵和 Ctrl+C 快捷鍵  
✅ **深色主題** - 現代化的深色介面設計

## 🎯 兩個版本

### 1. **image_viewer_simple.py** (推薦，無需安裝套件)
- ✅ 無需安裝任何額外套件
- ✅ 使用 tkinter 內建功能
- ⚠️ 僅支援 PNG 和 GIF 格式
- ✅ 適合快速使用

### 2. **image_viewer.py** (完整版，需要 Pillow)
- ⚠️ 需要安裝 Pillow 套件
- ✅ 支援所有常見圖片格式（PNG, JPG, JPEG, GIF, BMP, TIFF, WebP）
- ✅ 更好的圖片縮放品質
- ✅ 功能更完整

## 🚀 快速開始

### 方法一：使用簡易版（推薦新手）

直接執行，無需安裝任何套件：
```bash
py image_viewer_simple.py
```

### 方法二：使用完整版

1. 安裝 Pillow 套件：
```bash
py -m pip install Pillow
```

2. 執行程式：
```bash
py image_viewer.py
```

## 📖 使用說明

### 基本操作

1. **載入圖片**
   - 點擊「選擇資料夾」按鈕
   - 選擇包含圖片的資料夾
   - 程式會自動載入所有支援的圖片

2. **瀏覽圖片**
   - 點擊「<< 上一張」或「下一張 >>」按鈕
   - 或使用鍵盤左右方向鍵 (← →)

3. **複製圖片**
   - 點擊「複製到新資料夾」按鈕
   - 或按 Ctrl+C 快捷鍵
   - 圖片會複製到 `selected_images` 資料夾

4. **查看資訊**
   - 檔名和檔案大小顯示在頂部
   - 當前進度（第幾張/共幾張）顯示在底部

## ⌨️ 鍵盤快捷鍵

| 按鍵 | 功能 |
|------|------|
| `←` | 上一張圖片 |
| `→` | 下一張圖片 |
| `Ctrl+C` | 複製當前圖片 |

## 📁 輸出資料夾

複製的圖片會儲存在程式目錄下的 `selected_images` 資料夾中。
- 如果檔案名稱重複，會自動加上編號（例如：image_1.png, image_2.png）

## 🎨 介面特色

- **深色主題**：現代化的深色介面，減少眼睛疲勞
- **彩色按鈕**：不同功能使用不同顏色，易於識別
  - 綠色：選擇資料夾
  - 藍色：複製功能
  - 橙色：導航按鈕
- **即時資訊**：顯示檔名、大小、進度等資訊
- **響應式設計**：圖片自動縮放適應視窗大小

## 🔧 技術細節

- **GUI 框架**：tkinter (Python 內建)
- **圖片處理**：
  - 簡易版：tkinter.PhotoImage (內建)
  - 完整版：Pillow (PIL)
- **介面語言**：繁體中文
- **Python 版本**：3.6+

## ❓ 常見問題

**Q: 為什麼我的 JPG 圖片無法顯示？**  
A: 請使用完整版 `image_viewer.py` 並安裝 Pillow 套件。簡易版僅支援 PNG 和 GIF。

**Q: 如何安裝 Pillow？**  
A: 執行命令：`py -m pip install Pillow`

**Q: 複製的圖片存在哪裡？**  
A: 在程式所在目錄的 `selected_images` 資料夾中。

**Q: 可以同時複製多張圖片嗎？**  
A: 可以，瀏覽到想要的圖片後點擊複製，重複此操作即可。

## 📝 系統需求

- Windows / macOS / Linux
- Python 3.6 或更高版本
- tkinter (通常隨 Python 一起安裝)
- Pillow (僅完整版需要)

## 📦 備份功能

本專案內建自動備份功能，可以將程式碼備份到 GitHub 和 Google Drive！

### 🚀 快速備份

**最簡單的方式：** 雙擊 **`一鍵備份.bat`** 檔案即可！

### 📋 三種備份方式

1. **GitHub 備份** (`backup_to_github.py`)
   - ✅ 自動版本控制
   - ✅ 雲端儲存程式碼
   - ✅ 追蹤所有變更歷史
   - 📝 需要先安裝 Git

2. **Google Drive 備份** (`backup_to_google_drive.py`)
   - ✅ 自動建立 ZIP 壓縮檔
   - ✅ 上傳到 Google 雲端硬碟
   - ✅ 自動清理舊備份
   - 📝 需要安裝 Google Drive 桌面版

3. **一鍵備份** (`backup_all.py` 或 `一鍵備份.bat`)
   - ✅ 同時備份到 GitHub 和 Google Drive
   - ✅ 提供快速模式和完整模式
   - ✅ 顯示備份總結報告

### 📖 詳細說明

完整的備份功能使用指南請參閱：**[備份功能說明.md](備份功能說明.md)**

內容包括：
- 詳細的安裝步驟
- GitHub 和 Google Drive 設定教學
- 疑難排解指南
- 自動化備份設定
- 進階自訂選項

### ⚡ 快速使用

```bash
# 一鍵備份（推薦）
py backup_all.py

# 或雙擊執行
一鍵備份.bat

# 僅 GitHub 備份
py backup_to_github.py

# 僅 Google Drive 備份
py backup_to_google_drive.py
```

## 🎉 開始使用

現在就執行程式開始瀏覽您的圖片吧！

```bash
py image_viewer_simple.py
```

祝您使用愉快！ 😊
