# 複製 Original 影像工具使用說明

## 功能簡介
此工具會自動搜尋指定資料夾中所有檔名包含 "Original" 的圖檔，並將它們複製到新的資料夾中。

## 使用步驟

### 1. 啟動程式
執行 `copy_original_images.py`：
```bash
python copy_original_images.py
```

### 2. 選擇來源資料夾
- 點擊「選擇來源資料夾」按鈕
- 選擇包含 Original 圖檔的資料夾

### 3. 設定目標資料夾（可選）
- 預設目標資料夾為：`original_images`
- 如需變更，點擊「變更目標資料夾」按鈕選擇新位置

### 4. 開始複製
- 點擊「開始複製 Original 影像」按鈕
- 程式會自動搜尋並複製所有符合條件的圖檔

## 支援的圖片格式
- PNG (.png)
- JPEG (.jpg, .jpeg)
- GIF (.gif)
- BMP (.bmp)
- TIFF (.tiff)
- WebP (.webp)

## 特色功能

### 1. 智慧檔名搜尋
- 不區分大小寫（Original、original、ORIGINAL 都會被找到）
- 只要檔名中包含 "original" 字樣即可

### 2. 重複檔案處理
- 如果目標資料夾已存在同名檔案
- 會自動重新命名為 `檔名_1.副檔名`、`檔名_2.副檔名` 等

### 3. 即時狀態顯示
- 顯示搜尋進度
- 顯示每個檔案的複製狀態
- 顯示最終統計結果

### 4. 錯誤處理
- 如果某個檔案複製失敗，會繼續處理其他檔案
- 最後會顯示成功和失敗的檔案數量

## 使用範例

假設您的來源資料夾中有以下檔案：
```
photo_Original.jpg
image_original_001.png
Original_sunset.jpg
vacation.jpg
```

執行後，前三個檔案會被複製到目標資料夾，因為它們的檔名包含 "original"。

## 與其他工具的關係

本專案還包含其他影像複製工具：
- `copy_result_images.py` - 複製檔名包含 [Result] 的圖檔
- `copy_original_images.py` - 複製檔名包含 Original 的圖檔（本工具）

## 注意事項

1. **檔案安全**：本工具使用複製（copy）而非移動（move），原始檔案會保留在來源資料夾
2. **資料夾權限**：請確保您有讀取來源資料夾和寫入目標資料夾的權限
3. **磁碟空間**：複製前請確保目標磁碟有足夠空間

## 快速啟動批次檔（可選）

您可以建立一個批次檔來快速啟動此工具：

**複製Original影像.bat**
```batch
@echo off
python copy_original_images.py
pause
```

將此檔案儲存在與 `copy_original_images.py` 相同的資料夾中，之後只需雙擊即可啟動。
