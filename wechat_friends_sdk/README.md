# 🤖 微信好友信息获取工具

这是一个用Python获取微信好友信息的完整解决方案，提供了多种实现方法和丰富的功能。

## 📋 功能特性

- ✅ **多种实现方法**: 支持itchat、wechaty-python等多种库
- ✅ **好友信息获取**: 昵称、备注、性别、地区、个性签名等
- ✅ **群聊信息获取**: 群名称、成员列表等
- ✅ **数据导出**: 支持JSON、CSV格式导出
- ✅ **统计分析**: 性别分布、地区分布等统计功能
- ✅ **消息发送**: 支持向指定好友发送消息
- ✅ **搜索功能**: 快速搜索好友
- ✅ **交互界面**: 提供友好的命令行交互界面

## 🚀 快速开始

### 安装依赖

```bash
# 克隆或下载项目
cd wechat_friends_sdk

# 安装基础依赖
pip install itchat

# 或安装完整依赖
pip install -r requirements.txt
```

### 最简单的使用方式

```python
# 运行简化版本
python simple_example.py
```

### 完整功能使用

```python
# 使用itchat版本（推荐）
python itchat_example.py

# 使用wechaty版本
python wechaty_example.py

# 使用主程序（包含所有方法）
python main.py
```

## 📚 详细使用说明

### 方法1: itchat库（推荐⭐）

**优点**: 
- 稳定可靠，使用简单
- 功能完善，文档丰富
- 支持热重载登录

**基本使用**:
```python
import itchat

# 登录微信
itchat.auto_login()

# 获取好友列表
friends = itchat.get_friends()

# 显示好友信息
for friend in friends[1:6]:  # 显示前5个好友
    print(f"昵称: {friend['NickName']}")
    print(f"备注: {friend['RemarkName']}")
    print(f"城市: {friend['City']}")
```

**完整示例**:
```bash
python itchat_example.py
```

### 方法2: wechaty-python库

**优点**:
- 现代化设计，支持异步
- 跨平台支持
- 活跃的社区

**基本使用**:
```python
from wechaty import Wechaty
import asyncio

async def main():
    bot = Wechaty()
    await bot.start()

asyncio.run(main())
```

**完整示例**:
```bash
python wechaty_example.py
```

### 方法3: 简化版本（新手推荐🔰）

如果你是Python新手，建议从简化版本开始：

```bash
python simple_example.py
```

## 📊 数据结构说明

### 好友信息字段

```json
{
  "nickname": "好友昵称",
  "remark_name": "备注名称", 
  "sex": "性别(男/女/未知)",
  "province": "省份",
  "city": "城市",
  "signature": "个性签名",
  "username": "用户ID",
  "head_img_url": "头像URL"
}
```

### 群聊信息字段

```json
{
  "nickname": "群名称",
  "member_count": 群成员数量,
  "members": [
    {
      "nickname": "成员昵称",
      "display_name": "群内显示名"
    }
  ]
}
```

## 🔧 配置选项

### itchat配置

```python
# 热重载登录（保存登录状态）
itchat.auto_login(hotReload=True)

# 启用命令行二维码显示
itchat.auto_login(enableCmdQR=2)

# 自定义二维码回调
itchat.auto_login(qrCallback=custom_qr_callback)
```

### 数据导出配置

```python
# 导出为JSON
manager.export_to_json("my_friends.json")

# 导出为CSV
manager.export_to_csv("my_friends.csv")
```

## ⚠️ 重要注意事项

### 🔒 隐私和安全

1. **合法使用**: 仅用于个人学习和合法用途
2. **隐私保护**: 妥善保护获取到的个人信息
3. **遵守条款**: 遵守微信使用条款和相关法律法规
4. **数据安全**: 不要将个人数据上传到公共平台

### 🚨 使用限制

1. **微信限制**: 微信可能会对频繁操作进行限制
2. **账号安全**: 使用第三方库有一定风险，可能导致账号被限制
3. **功能限制**: 部分功能可能因微信协议更新而失效
4. **网络环境**: 需要稳定的网络环境

### 💡 最佳实践

1. **测试环境**: 建议先用测试账号进行测试
2. **适度使用**: 不要过于频繁地获取数据
3. **备份数据**: 定期备份重要的好友数据
4. **更新维护**: 定期更新依赖库到最新版本

## 🛠️ 故障排除

### 常见问题

**Q: 扫码登录失败？**
A: 检查网络连接，确保微信客户端正常，尝试重新扫码

**Q: 获取好友信息为空？**
A: 可能是权限问题，尝试重新登录或检查微信设置

**Q: 程序运行出错？**
A: 检查依赖库版本，查看错误日志，确保Python版本兼容

**Q: 导出文件乱码？**
A: 使用UTF-8编码打开文件，或使用Excel打开CSV时选择UTF-8

### 依赖问题解决

```bash
# 升级pip
pip install --upgrade pip

# 重新安装itchat
pip uninstall itchat
pip install itchat

# 安装特定版本
pip install itchat==1.3.10
```

## 📈 扩展功能

### 数据分析

```python
# 地区分析
def analyze_location(friends):
    cities = {}
    for friend in friends:
        city = friend.get('city', '未知')
        cities[city] = cities.get(city, 0) + 1
    return cities

# 好友活跃度分析
def analyze_activity(friends):
    # 基于个性签名更新时间等分析
    pass
```

### 可视化展示

```python
import matplotlib.pyplot as plt
import seaborn as sns

# 绘制性别分布饼图
def plot_gender_distribution(friends):
    # 实现数据可视化
    pass
```

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📄 许可证

本项目仅供学习和研究使用，请遵守相关法律法规。

## 🔗 相关链接

- [itchat官方文档](https://itchat.readthedocs.io/)
- [wechaty-python文档](https://python-wechaty.readthedocs.io/)
- [微信开放平台](https://developers.weixin.qq.com/)

## 📞 联系方式

如有问题或建议，欢迎通过以下方式联系：

- 提交Issue
- 发起Discussion
- 邮件联系

---

⭐ 如果这个项目对你有帮助，请给个Star支持一下！