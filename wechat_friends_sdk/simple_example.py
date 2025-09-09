#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的微信好友信息获取示例
适合快速上手使用
"""

def simple_itchat_example():
    """最简单的itchat使用示例"""
    try:
        import itchat
        
        print("🚀 启动微信登录...")
        # 登录微信（会弹出二维码）
        itchat.auto_login()
        
        print("✅ 登录成功！获取好友列表...")
        # 获取好友列表
        friends = itchat.get_friends()
        
        print(f"📊 好友总数: {len(friends)}")
        
        # 显示前10个好友信息
        print("\n📋 好友列表 (前10个):")
        for i, friend in enumerate(friends[1:11]):  # 跳过自己，显示前10个
            nickname = friend.get('NickName', '未知')
            remark = friend.get('RemarkName', '无备注')
            city = friend.get('City', '未知')
            print(f"{i+1:2d}. {nickname} ({remark}) - {city}")
        
        # 统计性别分布
        male_count = sum(1 for f in friends if f.get('Sex') == 1)
        female_count = sum(1 for f in friends if f.get('Sex') == 2)
        unknown_count = len(friends) - male_count - female_count
        
        print(f"\n👥 性别分布:")
        print(f"   男性: {male_count}")
        print(f"   女性: {female_count}")
        print(f"   未知: {unknown_count}")
        
        # 可选：发送消息给文件传输助手
        itchat.send('通过Python成功获取微信好友信息！', 'filehelper')
        print("✅ 已向文件传输助手发送确认消息")
        
        return friends
        
    except ImportError:
        print("❌ 请先安装itchat: pip install itchat")
        return None
    except Exception as e:
        print(f"❌ 获取失败: {str(e)}")
        return None


def quick_friend_analysis():
    """快速好友分析"""
    friends = simple_itchat_example()
    
    if not friends:
        return
    
    print("\n" + "="*50)
    print("           📈 好友分析报告")
    print("="*50)
    
    # 地区分析
    cities = {}
    provinces = {}
    
    for friend in friends[1:]:  # 跳过自己
        city = friend.get('City', '').strip()
        province = friend.get('Province', '').strip()
        
        if city:
            cities[city] = cities.get(city, 0) + 1
        if province:
            provinces[province] = provinces.get(province, 0) + 1
    
    # 显示热门城市
    print("🏙️  热门城市 (前5):")
    sorted_cities = sorted(cities.items(), key=lambda x: x[1], reverse=True)[:5]
    for city, count in sorted_cities:
        print(f"   {city}: {count} 人")
    
    # 显示热门省份
    print("\n🗺️  热门省份 (前5):")
    sorted_provinces = sorted(provinces.items(), key=lambda x: x[1], reverse=True)[:5]
    for province, count in sorted_provinces:
        print(f"   {province}: {count} 人")
    
    # 备注分析
    with_remark = sum(1 for f in friends[1:] if f.get('RemarkName'))
    total_friends = len(friends) - 1  # 减去自己
    remark_rate = (with_remark / total_friends) * 100
    
    print(f"\n📝 备注情况:")
    print(f"   有备注: {with_remark} 人 ({remark_rate:.1f}%)")
    print(f"   无备注: {total_friends - with_remark} 人")


def save_friends_to_file():
    """保存好友信息到文件"""
    try:
        import itchat
        import json
        from datetime import datetime
        
        print("🚀 获取好友信息并保存到文件...")
        
        # 登录并获取好友
        itchat.auto_login(hotReload=True)
        friends = itchat.get_friends()
        
        # 处理数据
        friends_data = []
        for friend in friends[1:]:  # 跳过自己
            friend_info = {
                '昵称': friend.get('NickName', ''),
                '备注': friend.get('RemarkName', ''),
                '性别': '男' if friend.get('Sex') == 1 else ('女' if friend.get('Sex') == 2 else '未知'),
                '省份': friend.get('Province', ''),
                '城市': friend.get('City', ''),
                '个性签名': friend.get('Signature', '').replace('\n', ' '),
            }
            friends_data.append(friend_info)
        
        # 保存为JSON文件
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"my_wechat_friends_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(friends_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 好友信息已保存到: {filename}")
        print(f"📊 共保存 {len(friends_data)} 个好友的信息")
        
        # 也保存为CSV格式
        try:
            import csv
            csv_filename = f"my_wechat_friends_{timestamp}.csv"
            
            with open(csv_filename, 'w', newline='', encoding='utf-8-sig') as f:
                if friends_data:
                    fieldnames = list(friends_data[0].keys())
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(friends_data)
            
            print(f"✅ CSV格式已保存到: {csv_filename}")
            
        except Exception as e:
            print(f"⚠️  CSV保存失败: {str(e)}")
        
        return friends_data
        
    except Exception as e:
        print(f"❌ 保存失败: {str(e)}")
        return None


def interactive_simple_mode():
    """简单交互模式"""
    print("🎯 微信好友信息获取工具 - 简单模式")
    print("\n选择功能:")
    print("1. 快速查看好友信息")
    print("2. 详细好友分析")
    print("3. 保存好友信息到文件")
    print("0. 退出")
    
    while True:
        try:
            choice = input("\n请选择 (0-3): ").strip()
            
            if choice == '0':
                print("👋 再见！")
                break
            elif choice == '1':
                simple_itchat_example()
            elif choice == '2':
                quick_friend_analysis()
            elif choice == '3':
                save_friends_to_file()
            else:
                print("❌ 请输入 0-3")
                
        except KeyboardInterrupt:
            print("\n\n👋 程序被中断，再见！")
            break
        except Exception as e:
            print(f"❌ 出错了: {str(e)}")


if __name__ == "__main__":
    print("=" * 60)
    print("          🤖 微信好友信息获取工具 (简化版)")
    print("=" * 60)
    print("\n⚠️  使用须知:")
    print("• 仅供个人学习和合法用途使用")
    print("• 请保护好获取到的个人隐私信息")
    print("• 首次使用需要扫码登录微信")
    print("• 需要安装 itchat: pip install itchat")
    
    confirm = input("\n✅ 确认继续使用？(y/N): ").strip().lower()
    
    if confirm in ['y', 'yes', '是']:
        interactive_simple_mode()
    else:
        print("程序已取消")