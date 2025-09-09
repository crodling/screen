#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
微信好友信息获取工具
支持多种方法获取微信好友信息
"""

import os
import json
import time
from datetime import datetime
from typing import List, Dict, Optional

class WeChatFriendsManager:
    """微信好友信息管理器"""
    
    def __init__(self):
        self.friends_data = []
        self.export_dir = "exports"
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)
    
    def save_friends_data(self, friends: List[Dict], method: str = "unknown"):
        """保存好友数据到文件"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.export_dir}/friends_{method}_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(friends, f, ensure_ascii=False, indent=2)
        
        print(f"好友数据已保存到: {filename}")
        return filename
    
    def print_friends_summary(self, friends: List[Dict]):
        """打印好友信息摘要"""
        print(f"\n=== 好友信息摘要 ===")
        print(f"总好友数量: {len(friends)}")
        
        # 统计性别分布
        gender_stats = {"男": 0, "女": 0, "未知": 0}
        for friend in friends:
            sex = friend.get('Sex', 0)
            if sex == 1:
                gender_stats["男"] += 1
            elif sex == 2:
                gender_stats["女"] += 1
            else:
                gender_stats["未知"] += 1
        
        print(f"性别分布: {gender_stats}")
        
        # 显示前5个好友信息
        print(f"\n前5个好友信息:")
        for i, friend in enumerate(friends[:5]):
            print(f"{i+1}. {friend.get('NickName', '未知')} - {friend.get('RemarkName', '无备注')}")


def method_1_itchat():
    """方法1: 使用itchat库获取好友信息"""
    print("=== 方法1: 使用itchat库 ===")
    
    try:
        import itchat
        
        print("正在启动微信登录...")
        print("请扫描二维码登录微信")
        
        # 自动登录
        itchat.auto_login(hotReload=True)
        
        print("登录成功！正在获取好友列表...")
        
        # 获取好友列表
        friends = itchat.get_friends(update=True)
        
        # 处理好友信息
        processed_friends = []
        for friend in friends[1:]:  # 跳过第一个（自己）
            friend_info = {
                'NickName': friend.get('NickName', ''),
                'RemarkName': friend.get('RemarkName', ''),
                'Sex': friend.get('Sex', 0),  # 0-未知, 1-男, 2-女
                'Province': friend.get('Province', ''),
                'City': friend.get('City', ''),
                'Signature': friend.get('Signature', ''),
                'UserName': friend.get('UserName', ''),
                'HeadImgUrl': friend.get('HeadImgUrl', ''),
            }
            processed_friends.append(friend_info)
        
        # 创建管理器并保存数据
        manager = WeChatFriendsManager()
        manager.save_friends_data(processed_friends, "itchat")
        manager.print_friends_summary(processed_friends)
        
        # 保持登录状态（可选）
        print("\n登录状态已保持，可以继续进行其他操作...")
        # itchat.run()  # 取消注释以保持登录状态
        
        return processed_friends
        
    except ImportError:
        print("❌ 未安装itchat库，请运行: pip install itchat")
        return None
    except Exception as e:
        print(f"❌ 获取好友信息失败: {str(e)}")
        return None


def method_2_wechaty():
    """方法2: 使用wechaty-python库获取好友信息"""
    print("\n=== 方法2: 使用wechaty-python库 ===")
    
    try:
        from wechaty import Wechaty, Contact
        import asyncio
        
        friends_list = []
        
        async def on_ready():
            print("机器人已准备就绪！")
            
            # 获取所有联系人
            contacts = await bot.Contact.find_all()
            
            for contact in contacts:
                if contact.is_friend():
                    friend_info = {
                        'name': contact.name,
                        'alias': await contact.alias(),
                        'gender': contact.gender(),
                        'province': contact.province(),
                        'city': contact.city(),
                        'signature': contact.signature(),
                        'id': contact.contact_id,
                    }
                    friends_list.append(friend_info)
            
            print(f"获取到 {len(friends_list)} 个好友")
            
            # 保存数据
            manager = WeChatFriendsManager()
            manager.save_friends_data(friends_list, "wechaty")
            
            # 停止机器人
            await bot.stop()
        
        # 创建机器人实例
        bot = Wechaty()
        bot.on('ready', on_ready)
        
        print("正在启动Wechaty机器人...")
        asyncio.run(bot.start())
        
        return friends_list
        
    except ImportError:
        print("❌ 未安装wechaty-python库，请运行: pip install wechaty")
        return None
    except Exception as e:
        print(f"❌ 获取好友信息失败: {str(e)}")
        return None


def method_3_wxpy():
    """方法3: 使用wxpy库获取好友信息（已停止维护，仅供参考）"""
    print("\n=== 方法3: 使用wxpy库（已停止维护） ===")
    
    try:
        from wxpy import Bot
        
        print("正在启动微信登录...")
        
        # 创建机器人实例
        bot = Bot(cache_path=True)
        
        print("登录成功！正在获取好友列表...")
        
        # 获取所有好友
        friends = bot.friends()
        
        processed_friends = []
        for friend in friends:
            friend_info = {
                'NickName': friend.nick_name,
                'RemarkName': friend.remark_name or '',
                'Sex': friend.sex,
                'Province': friend.province or '',
                'City': friend.city or '',
                'Signature': friend.signature or '',
                'UserName': friend.user_name,
            }
            processed_friends.append(friend_info)
        
        # 保存数据
        manager = WeChatFriendsManager()
        manager.save_friends_data(processed_friends, "wxpy")
        manager.print_friends_summary(processed_friends)
        
        return processed_friends
        
    except ImportError:
        print("❌ 未安装wxpy库，请运行: pip install wxpy")
        print("⚠️  注意：wxpy库已停止维护，建议使用其他方法")
        return None
    except Exception as e:
        print(f"❌ 获取好友信息失败: {str(e)}")
        return None


def interactive_menu():
    """交互式菜单"""
    print("\n" + "="*50)
    print("     微信好友信息获取工具")
    print("="*50)
    print("1. 使用 itchat 库 (推荐)")
    print("2. 使用 wechaty-python 库")
    print("3. 使用 wxpy 库 (已停止维护)")
    print("0. 退出")
    print("="*50)
    
    while True:
        try:
            choice = input("\n请选择方法 (0-3): ").strip()
            
            if choice == '0':
                print("退出程序")
                break
            elif choice == '1':
                method_1_itchat()
            elif choice == '2':
                method_2_wechaty()
            elif choice == '3':
                method_3_wxpy()
            else:
                print("❌ 无效选择，请输入 0-3")
                
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            print(f"❌ 程序出错: {str(e)}")


if __name__ == "__main__":
    print("微信好友信息获取工具")
    print("⚠️  重要提醒:")
    print("1. 请确保遵守相关法律法规")
    print("2. 仅用于合法用途，不得用于骚扰或营销")
    print("3. 请保护好获取到的个人信息")
    print("4. 使用前请先安装相应的依赖库")
    
    interactive_menu()