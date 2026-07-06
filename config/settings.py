# config/settings.py
import yaml
import os
from typing import Dict, Any


class Settings:
    """配置管理类"""

    def __init__(self, config_file: str = "config/config.yaml"):
        self.config_file = config_file
        self._config = {}
        self.load_config()

    def load_config(self):
        """加载配置文件"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self._config = yaml.safe_load(f)
        else:
            # 默认配置
            self._config = self._get_default_config()
            self._save_default_config()

    def _get_default_config(self) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            'app': {
                'name': 'Python API Framework',
                'version': '1.0.0',
                'debug': True,
                'host': '0.0.0.0',
                'port': 8000
            },
            'database': {
                'type': 'mysql',
                'path': 'data/app.db',
                'mysql': {
                    'host': '127.0.0.1',
                    'port': 3306,
                    'user': 'root',
                    'password': 'root',
                    'database': 'test'
                },
                'pool_size': 10,
                'echo': False
            },
            'log': {
                'level': 'INFO',
                'file': 'logs/app.log',
                'max_bytes': 10485760,
                'backup_count': 5
            }
        }

    def _save_default_config(self):
        """保存默认配置文件"""
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
        with open(self.config_file, 'w', encoding='utf-8') as f:
            yaml.dump(self._config, f, allow_unicode=True, default_flow_style=False)

    @property
    def app_config(self) -> Dict[str, Any]:
        """获取应用配置"""
        return self._config.get('app', {})

    @property
    def database_config(self) -> Dict[str, Any]:
        """获取数据库配置"""
        return self._config.get('database', {})

    @property
    def log_config(self) -> Dict[str, Any]:
        """获取日志配置"""
        return self._config.get('log', {})

    def get(self, key: str, default=None):
        """获取配置值"""
        keys = key.split('.')
        value = self._config
        for k in keys:
            value = value.get(k, default)
            if value is None:
                return default
        return value


# 全局配置实例
settings = Settings()