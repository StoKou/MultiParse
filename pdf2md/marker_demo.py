# from marker.converters.pdf import PdfConverter
# from marker.models import create_model_dict
# from marker.config.parser import ConfigParser

# config = {
#     "output_format": "markdown",
#     "ADDITIONAL_KEY": "VALUE",
#     "output_dir": "/home/sk/MinerU/demo/marker_result"
# }
# config_parser = ConfigParser(config)

# converter = PdfConverter(
#     config=config_parser.generate_config_dict(),
#     artifact_dict=create_model_dict(),
#     processor_list=config_parser.get_processors(),
#     renderer=config_parser.get_renderer(),
#     llm_service=config_parser.get_llm_service()
# )
# rendered = converter("/home/sk/MinerU/demo/pdfs/demo1.pdf")

import requests
import json
import os
import base64

post_data = {
    'filepath': '/home/sk/MinerU/demo/pdfs/demo1.pdf',
    # Add other params here
    "output_format": "markdown"
}

result = requests.post("http://localhost:8001/marker", data=json.dumps(post_data)).json()
os.makedirs("/home/sk/MinerU/demo/marker_result", exist_ok=True)

# 保存结果为markdown文档
output_file = "/home/sk/MinerU/demo/marker_result/demo1"

# 判断返回结果是否为有效的JSON格式
if isinstance(result, dict):
    # 如果是字典类型（已经是解析后的JSON）
    if 'output' in result:
        # 保存output为markdown文档
        with open(output_file + ".md", "w", encoding="utf-8") as f:
            f.write(result['output'])
        print(f"Markdown结果已保存到: {output_file}.md")
        
        # 处理images字段
        if 'images' in result and result['images']:
            images_dir = "/home/sk/MinerU/demo/marker_result/images"
            os.makedirs(images_dir, exist_ok=True)
            
            for i, base64_image in enumerate(result['images']):
                # 解码base64图片
                try:
                    # 如果base64字符串包含数据URL前缀，需要移除
                    if base64_image.startswith('data:'):
                        base64_image = base64_image.split(',')[1]
                    
                    image_data = base64.b64decode(base64_image)
                    image_path = os.path.join(images_dir, f"image_{i+1}.jpg")
                    
                    with open(image_path, "wb") as img_file:
                        img_file.write(image_data)
                    print(f"图片已保存到: {image_path}")
                except Exception as e:
                    print(f"保存图片 {i+1} 时出错: {e}")
    else:
        # 保存为JSON格式
        with open(output_file + ".json", "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"JSON结果已保存到: {output_file}.json")
else:
    # 如果是字符串，尝试解析为JSON
    try:
        result_dict = json.loads(result)
        if 'output' in result_dict:
            # 保存output为markdown文档
            with open(output_file + ".md", "w", encoding="utf-8") as f:
                f.write(result_dict['output'])
            print(f"Markdown结果已保存到: {output_file}.md")
            
            # 处理images字段
            if 'images' in result_dict and result_dict['images']:
                images_dir = "/home/sk/MinerU/demo/marker_result/images"
                os.makedirs(images_dir, exist_ok=True)
                
                for i, base64_image in enumerate(result_dict['images']):
                    # 解码base64图片
                    try:
                        # 如果base64字符串包含数据URL前缀，需要移除
                        if base64_image.startswith('data:'):
                            base64_image = base64_image.split(',')[1]
                        
                        image_data = base64.b64decode(base64_image)
                        image_path = os.path.join(images_dir, f"image_{i+1}.jpg")
                        
                        with open(image_path, "wb") as img_file:
                            img_file.write(image_data)
                        print(f"图片已保存到: {image_path}")
                    except Exception as e:
                        print(f"保存图片 {i+1} 时出错: {e}")
        else:
            # 保存为JSON格式
            with open(output_file + ".json", "w", encoding="utf-8") as f:
                json.dump(result_dict, f, ensure_ascii=False, indent=2)
            print(f"JSON结果已保存到: {output_file}.json")
    except json.JSONDecodeError:
        # 如果不是有效的JSON格式，直接写入原始内容
        with open(output_file + ".txt", "w", encoding="utf-8") as f:
            f.write(str(result))
        print(f"原始结果已保存到: {output_file}.txt")