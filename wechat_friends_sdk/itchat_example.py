#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用itchat库获取微信好友信息的详细示例
这是最常用和稳定的方法
"""

import itchat
import json
import time
from datetime import datetime
import os


class ItchatFriendsManager:
    """基于itchat的微信好友管理器"""
    
    def __init__(self):
        self.friends = []
        self.groups = []
        
    def login(self, hot_reload=True):
        """登录微信"""
        print("正在启动微信登录...")
        print("请用微信扫描二维码登录")
        
        # 自动登录，hot_reload=True可以保存登录状态
        itchat.auto_login(hotReload=hot_reload, enableCmdQR=2)
        print("✅ 登录成功！")
        
    def get_friends_info(self, detailed=True):
        """获取好友详细信息"""
        print("正在获取好友列表...")
        
        # 获取好友列表，update=True强制更新
        friends_raw = itchat.get_friends(update=True)
        
        # 处理好友信息（跳过第一个，因为是自己）
        self.friends = []
        for friend in friends_raw[1:]:
            friend_info = {
                'nickname': friend.get('NickName', ''),
                'remark_name': friend.get('RemarkName', ''),
                'sex': self._parse_sex(friend.get('Sex', 0)),
                'province': friend.get('Province', ''),
                'city': friend.get('City', ''),
                'signature': friend.get('Signature', '').replace('\n', ' '),
                'username': friend.get('UserName', ''),
                'head_img_url': friend.get('HeadImgUrl', ''),
            }
            
            # 如果需要详细信息，可以获取更多字段
            if detailed:
                friend_info.update({
                    'verify_flag': friend.get('VerifyFlag', 0),
                    'contact_flag': friend.get('ContactFlag', 0),
                    'member_count': friend.get('MemberCount', 0),
                    'hide_input_bar_flag': friend.get('HideInputBarFlag', 0),
                })
            
            self.friends.append(friend_info)
        
        print(f"✅ 获取到 {len(self.friends)} 个好友")
        return self.friends
    
    def get_groups_info(self):
        """获取群聊信息"""
        print("正在获取群聊列表...")
        
        # 获取群聊列表
        chatrooms = itchat.get_chatrooms(update=True)
        
        self.groups = []
        for room in chatrooms:
            group_info = {
                'nickname': room.get('NickName', ''),
                'username': room.get('UserName', ''),
                'member_count': room.get('MemberCount', 0),
                'owner_username': room.get('OwnerUin', ''),
            }
            
            # 获取群成员信息
            members = []
            for member in room.get('MemberList', []):
                member_info = {
                    'nickname': member.get('NickName', ''),
                    'display_name': member.get('DisplayName', ''),
                    'username': member.get('UserName', ''),
                }
                members.append(member_info)
            
            group_info['members'] = members
            self.groups.append(group_info)
        
        print(f"✅ 获取到 {len(self.groups)} 个群聊")
        return self.groups
    
    def search_friends(self, keyword):
        """搜索好友"""
        if not self.friends:
            self.get_friends_info()
        
        results = []
        keyword = keyword.lower()
        
        for friend in self.friends:
            if (keyword in friend['nickname'].lower() or 
                keyword in friend['remark_name'].lower() or
                keyword in friend['signature'].lower()):
                results.append(friend)
        
        return results
    
    def export_to_json(self, filename=None):
        """导出好友信息到JSON文件"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"friends_export_{timestamp}.json"
        
        # 确保导出目录存在
        os.makedirs("exports", exist_ok=True)
        filepath = os.path.join("exports", filename)
        
        export_data = {
            'export_time': datetime.now().isoformat(),
            'friends_count': len(self.friends),
            'groups_count': len(self.groups),
            'friends': self.friends,
            'groups': self.groups
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 数据已导出到: {filepath}")
        return filepath
    
    def export_to_csv(self, filename=None):
        """导出好友信息到CSV文件"""
        import csv
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"friends_export_{timestamp}.csv"
        
        os.makedirs("exports", exist_ok=True)
        filepath = os.path.join("exports", filename)
        
        with open(filepath, 'w', newline='', encoding='utf-8-sig') as f:
            if not self.friends:
                print("❌ 没有好友数据可导出")
                return None
            
            fieldnames = list(self.friends[0].keys())
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            
            writer.writeheader()
            writer.writerows(self.friends)
        
        print(f"✅ 数据已导出到: {filepath}")
        return filepath
    
    def print_statistics(self):
        """打印统计信息"""
        if not self.friends:
            print("❌ 没有好友数据")
            return
        
        print("\n" + "="*40)
        print("       好友统计信息")
        print("="*40)
        
        # 基本统计
        print(f"总好友数量: {len(self.friends)}")
        print(f"总群聊数量: {len(self.groups)}")
        
        # 性别统计
        sex_stats = {'男': 0, '女': 0, '未知': 0}
        for friend in self.friends:
            sex_stats[friend['sex']] += 1
        
        print(f"\n性别分布:")
        for sex, count in sex_stats.items():
            percentage = (count / len(self.friends)) * 100
            print(f"  {sex}: {count} ({percentage:.1f}%)")
        
        # 地区统计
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
        
        print(f"\n城市分布 (前5):")
        sorted_cities = sorted(cities.items(), key=lambda x: x[1], reverse=True)[:5]
        for city, count in sorted_cities:
            print(f"  {city}: {count}")
        
        # 备注统计
        with_remark = sum(1 for f in self.friends if f['remark_name'])
        print(f"\n备注情况:")
        print(f"  有备注: {with_remark}")
        print(f"  无备注: {len(self.friends) - with_remark}")
    
    def _parse_sex(self, sex_code):
        """解析性别代码"""
        sex_map = {0: '未知', 1: '男', 2: '女'}
        return sex_map.get(sex_code, '未知')
    
    def send_message_to_friend(self, keyword, message):
        """向指定好友发送消息"""
        friends = self.search_friends(keyword)
        if not friends:
            print(f"❌ 没有找到包含 '{keyword}' 的好友")
            return False
        
        if len(friends) > 1:
            print(f"找到多个好友，请选择:")
            for i, friend in enumerate(friends):
                print(f"{i+1}. {friend['nickname']} ({friend['remark_name']})")
            
            try:
                choice = int(input("请输入序号: ")) - 1
                if 0 <= choice < len(friends):
                    selected_friend = friends[choice]
                else:
                    print("❌ 无效选择")
                    return False
            except ValueError:
                print("❌ 请输入有效数字")
                return False
        else:
            selected_friend = friends[0]
        
        # 发送消息
        try:
            username = selected_friend['username']
            itchat.send(message, toUserName=username)
            print(f"✅ 消息已发送给 {selected_friend['nickname']}")
            return True
        except Exception as e:
            print(f"❌ 发送消息失败: {str(e)}")
            return False


def main():
    """主函数"""
    manager = ItchatFriendsManager()
    
    try:
        # 登录微信
        manager.login()
        
        while True:
            print("\n" + "="*40)
            print("     微信好友管理工具 (itchat)")
            print("="*40)
            print("1. 获取好友信息")
            print("2. 获取群聊信息") 
            print("3. 搜索好友")
            print("4. 查看统计信息")
            print("5. 导出为JSON")
            print("6. 导出为CSV")
            print("7. 发送消息")
            print("0. 退出")
            print("="*40)
            
            choice = input("请选择操作 (0-7): ").strip()
            
            if choice == '0':
                print("退出程序")
                break
            elif choice == '1':
                manager.get_friends_info()
                manager.print_statistics()
            elif choice == '2':
                manager.get_groups_info()
            elif choice == '3':
                keyword = input("请输入搜索关键词: ").strip()
                if keyword:
                    results = manager.search_friends(keyword)
                    print(f"\n找到 {len(results)} 个匹配的好友:")
                    for friend in results[:10]:  # 只显示前10个
                        print(f"  {friend['nickname']} ({friend['remark_name']}) - {friend['city']}")
            elif choice == '4':
                manager.print_statistics()
            elif choice == '5':
                manager.export_to_json()
            elif choice == '6':
                manager.export_to_csv()
            elif choice == '7':
                keyword = input("请输入好友关键词: ").strip()
                message = input("请输入要发送的消息: ").strip()
                if keyword and message:
                    manager.send_message_to_friend(keyword, message)
            else:
                print("❌ 无效选择")
                
    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"❌ 程序出错: {str(e)}")
    finally:
        # 登出
        try:
            itchat.logout()
            print("已登出微信")
        except:
            pass


if __name__ == "__main__":
    print("微信好友信息获取工具 (itchat版本)")
    print("\n⚠️  重要提醒:")
    print("1. 请确保已安装itchat: pip install itchat")
    print("2. 仅用于个人学习和合法用途")
    print("3. 请保护好获取到的个人信息")
    print("4. 遵守相关法律法规和微信使用条款")
    
    confirm = input("\n是否同意以上条款并继续? (y/N): ").strip().lower()
    if confirm in ['y', 'yes']:
        main()
    else:
        print("程序已取消")