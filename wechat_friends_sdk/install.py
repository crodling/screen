#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动安装脚本
帮助用户快速安装所需依赖
"""

import subprocess
import sys
import os

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python版本过低，需要Python 3.7+")
        return False
    print(f"✅ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True

def install_package(package):
    """安装单个包"""
    try:
        print(f"📦 正在安装 {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} 安装成功")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ {package} 安装失败")
        return False

def check_package_installed(package):
    """检查包是否已安装"""
    try:
        __import__(package)
        return True
    except ImportError:
        return False

def main():
    """主安装流程"""
    print("🚀 微信好友信息获取工具 - 依赖安装向导")
    print("=" * 50)
    
    # 检查Python版本
    if not check_python_version():
        return
    
    # 核心依赖包
    core_packages = [
        "requests",
        "pillow",
        "qrcode"
    ]
    
    # 可选依赖包
    optional_packages = {
        "itchat": "微信个人号接口库（推荐）",
        "wechaty": "现代化微信机器人框架",
        "pandas": "数据分析库",
        "matplotlib": "数据可视化库"
    }
    
    print("\n📋 检查核心依赖...")
    for package in core_packages:
        if check_package_installed(package):
            print(f"✅ {package} 已安装")
        else:
            install_package(package)
    
    print("\n📋 可选依赖安装:")
    for package, description in optional_packages.items():
        print(f"\n{package}: {description}")
        
        if check_package_installed(package):
            print(f"✅ {package} 已安装")
            continue
            
        choice = input(f"是否安装 {package}? (y/N): ").strip().lower()
        if choice in ['y', 'yes', '是']:
            install_package(package)
    
    # 特殊处理itchat（如果用户选择了基础安装）
    if not check_package_installed('itchat'):
        print("\n⚠️  建议安装itchat以获得完整功能")
        choice = input("是否现在安装itchat? (Y/n): ").strip().lower()
        if choice not in ['n', 'no', '否']:
            install_package('itchat')
    
    print("\n🎉 安装完成！")
    print("\n📚 使用方法:")
    print("1. 运行简单示例: python simple_example.py")
    print("2. 运行完整版本: python itchat_example.py")
    print("3. 查看帮助文档: 阅读 README.md")
    
    # 运行简单测试
    print("\n🧪 运行连接测试...")
    try:
        import itchat
        print("✅ itchat 导入成功")
        
        # 测试网络连接
        import requests
        response = requests.get("https://www.baidu.com", timeout=5)
        if response.status_code == 200:
            print("✅ 网络连接正常")
        else:
            print("⚠️  网络连接可能有问题")
            
    except ImportError as e:
        print(f"⚠️  导入测试失败: {e}")
    except Exception as e:
        print(f"⚠️  测试出现问题: {e}")

if __name__ == "__main__":
    main()