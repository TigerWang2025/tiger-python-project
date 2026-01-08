from pathlib import Path

class Route:
    _config_path = None
    _resource_path = None

    @classmethod
    def read_config(cls):
        # 获取根路径位置
        project_dir = Path(__file__).resolve().parent.parent.absolute()

        # 构建配置文件路径
        cls._config_path = project_dir / 'config' / 'setting.properties'

        # 构建资源文件路径
        cls._resource_path = project_dir / 'resource'

        return cls._config_path, cls._resource_path

    @classmethod
    def get_config_path(cls):
        if cls._config_path is None:
            cls.read_config()
        return cls._config_path

    @classmethod
    def get_resource_path(cls):
        if cls._resource_path is None:
            cls.read_config()
        return cls._resource_path
