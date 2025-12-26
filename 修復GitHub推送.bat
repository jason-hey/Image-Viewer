@echo off
chcp 65001 >nul
title GitHub 推送問題修復工具

echo.
echo ========================================
echo   GitHub 推送問題修復工具
echo ========================================
echo.

py fix_github_push.py

pause
