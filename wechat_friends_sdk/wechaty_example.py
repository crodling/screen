#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用wechaty-python库获取微信好友信息的示例
这是一个更现代化的解决方案，支持多种协议
"""

import asyncio
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

try:
    from wechaty import Wechaty, Contact, Room, Message
    from wechaty.user import ContactSelf
    WECHATY_AVAILABLE = True
except ImportError:
    WECHATY_AVAILABLE = False
    print("❌ wechaty-python未安装，请运行: pip install wechaty")


class WechatyFriendsManager:
    """基于wechaty-python的微信好友管理器"""
    
    def __init__(self):
        self.bot: Optional[Wechaty] = None
        self.friends: List[Dict] = []
        self.rooms: List[Dict] = []
        self.self_contact: Optional[ContactSelf] = None
        
    async def initialize_bot(self):
        """初始化机器人"""
        if not WECHATY_AVAILABLE:
            raise ImportError("wechaty-python库未安装")
        
        self.bot = Wechaty()
        
        # 注册事件处理器
        self.bot.on('scan', self.on_scan)
        self.bot.on('login', self.on_login)
        self.bot.on('ready', self.on_ready)
        self.bot.on('logout', self.on_logout)
        self.bot.on('message', self.on_message)
        
        return self.bot
    
    async def on_scan(self, qr_code: str, status: int):
        """扫码事件"""
        print(f"扫码登录状态: {status}")
        print(f"请使用微信扫描二维码: {qr_code}")
    
    async def on_login(self, contact: ContactSelf):
        """登录成功事件"""
        self.self_contact = contact
        print(f"✅ 登录成功: {contact.name}")
    
    async def on_ready(self):
        """机器人准备就绪事件"""
        print("🤖 机器人已准备就绪！")
        await self.get_all_contacts()
        await self.get_all_rooms()
    
    async def on_logout(self, contact: ContactSelf):
        """登出事件"""
        print(f"👋 已登出: {contact.name}")
    
    async def on_message(self, message: Message):
        """消息事件处理"""
        # 这里可以添加自动回复等功能
        pass
    
    async def get_all_contacts(self):
        """获取所有联系人"""
        if not self.bot:
            raise RuntimeError("机器人未初始化")
        
        print("正在获取联系人列表...")
        
        try:
            contacts = await self.bot.Contact.find_all()
            self.friends = []
            
            for contact in contacts:
                if contact.is_friend():
                    friend_info = {
                        'id': contact.contact_id,
                        'name': contact.name,
                        'alias': await contact.alias() or '',
                        'gender': self._parse_gender(contact.gender()),
                        'type': contact.type().name,
                        'province': contact.province() or '',
                        'city': contact.city() or '',
                        'signature': contact.signature() or '',
                        'is_friend': contact.is_friend(),
                        'is_official': contact.is_official(),
                        'is_personal': contact.is_personal(),
                    }
                    self.friends.append(friend_info)
            
            print(f"✅ 获取到 {len(self.friends)} 个好友")
            return self.friends
            
        except Exception as e:
            print(f"❌ 获取联系人失败: {str(e)}")
            return []
    
    async def get_all_rooms(self):
        """获取所有群聊"""
        if not self.bot:
            raise RuntimeError("机器人未初始化")
        
        print("正在获取群聊列表...")
        
        try:
            rooms = await self.bot.Room.find_all()
            self.rooms = []
            
            for room in rooms:
                # 获取群成员
                members = await room.member_all()
                member_list = []
                
                for member in members:
                    member_info = {
                        'id': member.contact_id,
                        'name': member.name,
                        'alias': await room.alias(member) or '',
                    }
                    member_list.append(member_info)
                
                room_info = {
                    'id': room.room_id,
                    'topic': await room.topic(),
                    'member_count': len(members),
                    'members': member_list,
                    'announce': await room.announce() or '',
                }
                self.rooms.append(room_info)
            
            print(f"✅ 获取到 {len(self.rooms)} 个群聊")
            return self.rooms
            
        except Exception as e:
            print(f"❌ 获取群聊失败: {str(e)}")
            return []
    
    async def search_contact(self, name: str):
        """搜索联系人"""
        if not self.bot:
            raise RuntimeError("机器人未初始化")
        
        try:
            contact = await self.bot.Contact.find({'name': name})
            if contact:
                return {
                    'id': contact.contact_id,
                    'name': contact.name,
                    'alias': await contact.alias() or '',
                    'gender': self._parse_gender(contact.gender()),
                    'is_friend': contact.is_friend(),
                }
            return None
        except Exception as e:
            print(f"❌ 搜索联系人失败: {str(e)}")
            return None
    
    async def send_message_to_contact(self, name: str, message: str):
        """向指定联系人发送消息"""
        if not self.bot:
            raise RuntimeError("机器人未初始化")
        
        try:
            contact = await self.bot.Contact.find({'name': name})
            if contact:
                await contact.say(message)
                print(f"✅ 消息已发送给: {name}")
                return True
            else:
                print(f"❌ 未找到联系人: {name}")
                return False
        except Exception as e:
            print(f"❌ 发送消息失败: {str(e)}")
            return False
    
    async def create_room(self, contact_list: List[str], topic: str):
        """创建群聊"""
        if not self.bot:
            raise RuntimeError("机器人未初始化")
        
        try:
            contacts = []
            for name in contact_list:
                contact = await self.bot.Contact.find({'name': name})
                if contact:
                    contacts.append(contact)
            
            if len(contacts) >= 2:
                room = await self.bot.Room.create(contacts, topic)
                print(f"✅ 群聊创建成功: {topic}")
                return room
            else:
                print("❌ 至少需要2个联系人才能创建群聊")
                return None
        except Exception as e:
            print(f"❌ 创建群聊失败: {str(e)}")
            return None
    
    def export_to_json(self, filename: str = None):
        """导出数据到JSON文件"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"wechaty_export_{timestamp}.json"
        
        os.makedirs("exports", exist_ok=True)
        filepath = os.path.join("exports", filename)
        
        export_data = {
            'export_time': datetime.now().isoformat(),
            'self_info': {
                'name': self.self_contact.name if self.self_contact else '',
                'id': self.self_contact.contact_id if self.self_contact else '',
            },
            'friends_count': len(self.friends),
            'rooms_count': len(self.rooms),
            'friends': self.friends,
            'rooms': self.rooms,
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 数据已导出到: {filepath}")
        return filepath
    
    def print_statistics(self):
        """打印统计信息"""
        print("\n" + "="*40)
        print("     微信数据统计 (Wechaty)")
        print("="*40)
        
        if self.self_contact:
            print(f"当前用户: {self.self_contact.name}")
        
        print(f"好友数量: {len(self.friends)}")
        print(f"群聊数量: {len(self.rooms)}")
        
        # 性别统计
        if self.friends:
            gender_stats = {'男': 0, '女': 0, '未知': 0}
            for friend in self.friends:
                gender_stats[friend['gender']] += 1
            
            print(f"\n性别分布:")
            for gender, count in gender_stats.items():
                percentage = (count / len(self.friends)) * 100
                print(f"  {gender}: {count} ({percentage:.1f}%)")
        
        # 地区统计
        if self.friends:
            provinces = {}
            cities = {}
            for friend in self.friends:
                province = friend['province'] or '未知'
                city = friend['city'] or '未知'
                provinces[province] = provinces.get(province, 0) + 1
                cities[city] = cities.get(city, 0) + 1
            
            print(f"\n省份分布 (前5):")
            sorted_provinces = sorted(provinces.items(), key=lambda x: x[1], reverse=True)[:5]
            for province, count in sorted_provinces:
                print(f"  {province}: {count}")
        
        # 群聊统计
        if self.rooms:
            total_members = sum(room['member_count'] for room in self.rooms)
            avg_members = total_members / len(self.rooms)
            print(f"\n群聊统计:")
            print(f"  平均群成员数: {avg_members:.1f}")
            print(f"  最大群: {max(self.rooms, key=lambda x: x['member_count'])['member_count']} 人")
    
    def _parse_gender(self, gender):
        """解析性别"""
        if hasattr(gender, 'name'):
            gender_name = gender.name.lower()
            if 'male' in gender_name:
                return '男'
            elif 'female' in gender_name:
                return '女'
        return '未知'
    
    async def start_bot(self):
        """启动机器人"""
        if not self.bot:
            await self.initialize_bot()
        
        print("正在启动Wechaty机器人...")
        await self.bot.start()
    
    async def stop_bot(self):
        """停止机器人"""
        if self.bot:
            await self.bot.stop()
            print("机器人已停止")


async def interactive_menu(manager: WechatyFriendsManager):
    """交互式菜单"""
    while True:
        print("\n" + "="*40)
        print("   微信好友管理工具 (Wechaty)")
        print("="*40)
        print("1. 查看统计信息")
        print("2. 搜索联系人")
        print("3. 发送消息")
        print("4. 导出数据")
        print("5. 创建群聊")
        print("0. 退出")
        print("="*40)
        
        choice = input("请选择操作 (0-5): ").strip()
        
        if choice == '0':
            await manager.stop_bot()
            break
        elif choice == '1':
            manager.print_statistics()
        elif choice == '2':
            name = input("请输入联系人姓名: ").strip()
            if name:
                result = await manager.search_contact(name)
                if result:
                    print(f"找到联系人: {result}")
                else:
                    print("未找到该联系人")
        elif choice == '3':
            name = input("请输入联系人姓名: ").strip()
            message = input("请输入消息内容: ").strip()
            if name and message:
                await manager.send_message_to_contact(name, message)
        elif choice == '4':
            manager.export_to_json()
        elif choice == '5':
            print("创建群聊功能")
            topic = input("请输入群聊名称: ").strip()
            members_str = input("请输入成员姓名(用逗号分隔): ").strip()
            if topic and members_str:
                members = [name.strip() for name in members_str.split(',')]
                await manager.create_room(members, topic)
        else:
            print("❌ 无效选择")


async def main():
    """主函数"""
    if not WECHATY_AVAILABLE:
        print("❌ 请先安装wechaty-python:")
        print("pip install wechaty")
        return
    
    manager = WechatyFriendsManager()
    
    try:
        # 启动机器人
        await manager.start_bot()
        
        # 等待一段时间让数据加载完成
        await asyncio.sleep(3)
        
        # 启动交互菜单
        await interactive_menu(manager)
        
    except KeyboardInterrupt:
        print("\n程序被用户中断")
        await manager.stop_bot()
    except Exception as e:
        print(f"❌ 程序出错: {str(e)}")
        await manager.stop_bot()


if __name__ == "__main__":
    print("微信好友信息获取工具 (Wechaty版本)")
    print("\n⚠️  重要提醒:")
    print("1. 请确保已安装wechaty-python: pip install wechaty")
    print("2. 首次使用可能需要下载依赖文件")
    print("3. 仅用于个人学习和合法用途")
    print("4. 请保护好获取到的个人信息")
    
    confirm = input("\n是否同意以上条款并继续? (y/N): ").strip().lower()
    if confirm in ['y', 'yes']:
        asyncio.run(main())
    else:
        print("程序已取消")