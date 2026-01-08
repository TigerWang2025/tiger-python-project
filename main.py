from pathlib import Path
from init.helper import PropertiesReader
from init.route import Route
from utils.ExcelToJsonExecute import ExcelToJsonExecute
def main():
    # 创建properties读取器实例
    # 以下为相对路径，报错
    # config = PropertiesReader('../config/setting.properties')
    # 以下为绝对路径，成功 ，需引用 import os
    # current_dir = os.path.dirname(os.path.abspath(__file__))
    # config_path = os.path.join(current_dir, '..', 'config', 'setting.properties')
    # config = PropertiesReader(config_path)
    # 以下为相对路径，建议以后常用此方式，需引用  from pathlib import Path
    #config_path = Path(__file__).parent.parent / 'config' / 'setting.properties'
    
    # ######################以下为源旧代码######################
    config_path = Route.get_config_path()
    print("配置文件路径", config_path)
    config = PropertiesReader(config_path)

    # 读取sheet_name、excel_path配置
    sheet_name = config.get('sheet_name')
    print(f"读取到的sheet_name: {sheet_name}")
    excel_path: str = str(Path(Route.get_resource_path()) / config.get('excel_file_name'))
    print(f"读取到的excel_path: {excel_path}")
    # 使用示例
    #excel_path = 'D:\\WorkSpace\\Test.xlsx'  # 替换为你的Excel文件路径
    #sheet_name = 'TestData'  # 替换为你要读取的页签名称
    print("json:", ExcelToJsonExecute.excel_to_json(excel_path, sheet_name))

    # # 假设要找的数据是ClumA01 = Test01
    user_input = input("请输入查询字段：")
    tempData = ExcelToJsonExecute.excel_to_json(excel_path, sheet_name)
    ExcelToJsonExecute.find_content_byidall(tempData, user_input)

    print("查询ClumA06结果：", ExcelToJsonExecute.find_content_byId(tempData, user_input))

    # ######################以下为新源代码######################
    # config_path = Route.get_config_path()
    # print("配置文件路径", config_path)

    # # 创建properties读取器实例
    # config = PropertiesReader(config_path)

    # # 读取sheet_name、excel_path配置
    # sheet_name = config.get('sheet_name')
    # print(f"读取到的sheet_name: {sheet_name}")

    # excel_path_str = str(Path(Route.get_resource_path()) / config.get('excel_path'))
    # print(f"读取到的excel_path: {excel_path_str}")

    # # 使用示例
    # tempdata = ExcelToJsonExecute.excel_to_json(excel_path_str, sheet_name)
    # print("json:", tempdata)

    # # 用户查询
    # user_input = input("请输入查询字段：")
    # ExcelToJsonExecute.find_content_byidall(tempdata, user_input)

    # result = ExcelToJsonExecute.find_content_byId(tempdata, user_input)
    # print("查询ClumA06结果：", result)
if __name__ == "__main__":
    main()