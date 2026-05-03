# frePPLe 项目启动指南

## 1. 环境准备

| 步骤 | 命令/操作 |
|------|-----------|
| 安装 Python 3.12 | 下载安装包并安装到 `C:\Program Files\Python312` |
| 创建虚拟环境 | `"C:\Program Files\Python312\python.exe" -m venv d:\Src\frepple\venv` |

## 2. 安装依赖

```bash
d:\Src\frepple\venv\Scripts\pip.exe install -r d:\Src\frepple\requirements.txt
```

## 3. 数据库配置

| 配置项 | 值 |
|--------|-----|
| 主机 | localhost |
| 端口 | 5432 |
| 用户名 | postgres |
| 密码 | P@ssw0rd |
| 数据库名 | frepple |

**创建数据库：**
```python
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

conn = psycopg2.connect(host='localhost', port='5432', user='postgres', password='P@ssw0rd', dbname='postgres')
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cur = conn.cursor()

for db_name in ['frepple0', 'frepple1', 'frepple2']:
    cur.execute(f'CREATE DATABASE {db_name}')

conn.close()
```

## 4. 初始化数据库

```bash
# 设置环境变量
$env:POSTGRES_HOST="localhost"
$env:POSTGRES_PORT="5432"
$env:POSTGRES_USER="postgres"
$env:POSTGRES_PASSWORD="P@ssw0rd"
$env:POSTGRES_DBNAME="frepple"

# 运行迁移
d:\Src\frepple\venv\Scripts\python.exe d:\Src\frepple\frepplectl.py migrate

# 导入演示数据（可选）
d:\Src\frepple\venv\Scripts\python.exe d:\Src\frepple\frepplectl.py loaddata demo
```

## 5. 创建管理员账号

```python
import os

os.environ['POSTGRES_HOST'] = 'localhost'
os.environ['POSTGRES_PORT'] = '5432'
os.environ['POSTGRES_USER'] = 'postgres'
os.environ['POSTGRES_PASSWORD'] = 'P@ssw0rd'
os.environ['POSTGRES_DBNAME'] = 'frepple'
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "freppledb.settings")

import django
django.setup()

from freppledb.common.models import User
User.objects.create_superuser('admin', 'admin@example.com', 'admin')
```

## 6. 启动网站

```bash
$env:POSTGRES_HOST="localhost"
$env:POSTGRES_PORT="5432"
$env:POSTGRES_USER="postgres"
$env:POSTGRES_PASSWORD="P@ssw0rd"
$env:POSTGRES_DBNAME="frepple"

d:\Src\frepple\venv\Scripts\python.exe d:\Src\frepple\frepplectl.py runserver 0.0.0.0:8000
```

## 7. 访问

- **网址**: http://localhost:8000
- **用户名**: admin
- **密码**: 你设置的密码

---

## 关键文件位置

| 文件 | 说明 |
|------|------|
| `d:\Src\frepple\frepplectl.py` | 管理命令入口 |
| `d:\Src\frepple\djangosettings.py` | Django 配置 |
| `d:\Src\frepple\requirements.txt` | Python 依赖 |
| `d:\Src\frepple\venv\` | Python 虚拟环境 |
