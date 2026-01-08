import pandas as pd
from pathlib import Path
from init.helper import PropertiesReader
from init.route import Route


class ExcelToJsonExecute:
    def __init__(self):
        # 在初始化时确保路径已加载
        Route.get_config_path()

    @staticmethod
    def excel_to_json(excel_path, sheet_name):
        print("接收到的路径excel_path：", excel_path)
        # 读取Excel文件的指定页签
        df = pd.read_excel(excel_path, sheet_name=sheet_name)

        # 将DataFrame转换为JSON格式
        json_data = df.to_dict(orient='records')
        return json_data

    @staticmethod
    def find_content_byidall(data, id):
        result = []
        for item in data:
            if item['ClumA01'] == id:
                result.append(item)
        print("查询结果Json：", result)
        return result

    @staticmethod
    def find_content_byId(data, id):
        for item in data:
            if item['ClumA01'] == id:
                return item['ClumA06']
        return None