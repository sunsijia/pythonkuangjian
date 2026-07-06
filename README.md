# Python API Framework

基于 FastAPI + SQLAlchemy 构建的现代化 RESTful API 框架，支持多数据库连接、完善的日志系统和清晰的分层架构。

## 📋 目录

- [项目简介](#项目简介)
- [主要特性](#主要特性)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [快速开始](#快速开始)
- [配置说明](#配置说明)
- [API 文档](#api-文档)
- [开发指南](#开发指南)
- [部署说明](#部署说明)
- [常见问题](#常见问题)

## 🎯 项目简介

这是一个生产级别的 Python API 框架模板，采用模块化设计，支持 SQLite 和 MySQL 数据库，内置用户管理模块和多数据库支持示例。项目遵循最佳实践，适合快速构建可扩展的 Web API 服务。

## ✨ 主要特性

- 🚀 **高性能**: 基于 FastAPI 异步框架，性能卓越
- 🗄️ **多数据库支持**: 同时支持 SQLite 和 MySQL，可配置多数据库连接
- 📊 **ORM 集成**: 使用 SQLAlchemy 2.0，提供强大的数据库操作能力
- ✅ **数据验证**: Pydantic 驱动的数据验证和序列化
- 📝 **自动文档**: 自动生成 OpenAPI 和 Swagger 文档
- 🪵 **日志系统**: 完善的日志记录，支持文件轮转和多级别日志
- 🔧 **配置管理**: YAML 配置文件，支持环境切换
- 🏗️ **分层架构**: 清晰的代码组织（Models/Routes/Schemas/Utils）
- 🌐 **CORS 支持**: 跨域资源共享配置
- 🔄 **热重载**: 开发模式支持代码自动重载

## 🛠️ 技术栈

| 类别 | 技术 | 版本 | 说明 |
|------|------|------|------|
| **Web 框架** | FastAPI | 0.123.5 | 现代、高性能的 Web 框架 |
| **服务器** | Uvicorn | 0.24.0 | ASGI 服务器 |
| **ORM** | SQLAlchemy | 2.0.23 | Python SQL 工具包和 ORM |
| **数据验证** | Pydantic | 2.5.0 | 数据验证和设置管理 |
| **数据库驱动** | PyMySQL | 1.1.0 | MySQL 数据库驱动 |
| **配置管理** | PyYAML | 6.0.1 | YAML 解析库 |
| **邮件验证** | email-validator | 2.1.0 | 邮箱地址验证 |
| **文件上传** | python-multipart | >=0.0.18 |  multipart 表单支持 |

### 架构说明

项目采用经典的三层架构：

1. **Models (数据模型层)**: 定义数据库表结构和关系
2. **Schemas (数据验证层)**: 定义 API 请求/响应的数据格式和验证规则
3. **Routes (路由层)**: 处理 HTTP 请求，业务逻辑编排

## 🚀 快速开始

### 前置要求

- Python 3.8+
- pip 包管理器
- MySQL 数据库（可选，如使用 SQLite 则不需要）

#### 安装依赖
pip install -r requirements.txt

#### 配置数据库

**选项 A: 使用 SQLite（无需配置）**

编辑 `config/config.yaml`：

#### 启动应用

python main.py
####  访问应用

- **API 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc
- **健康检查**: http://localhost:8000/health
- **根路径**: http://localhost:8000/

## ⚙️ 配置说明

### 配置文件结构

`config/config.yaml` 包含三个主要配置部分：

#### 应用配置

- yaml 
- app: 
- name: "Python API Framework" # 应用名称 
- version: "1.0.0" # 版本号 
- debug: true # 调试模式 
- host: "0.0.0.0" # 监听地址 
- port: 8000# 监听端口
