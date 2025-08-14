import os
import shutil
import glob
from pathlib import Path

def process(input_path, output_path):
    """
    处理函数：从输入路径的各个文件夹的auto目录中提取md文件到输出路径
    
    Args:
        input_path (str): 输入文件路径，包含多个子文件夹
        output_path (str): 输出保存路径
    
    Returns:
        list: 处理成功的md文件列表
    """
    # 确保输出路径存在，不存在则创建
    Path(output_path).mkdir(parents=True, exist_ok=True)
    
    processed_files = []
    
    # 遍历输入路径下的所有子文件夹
    for item in os.listdir(input_path):
        item_path = os.path.join(input_path, item)
        
        # 检查是否为文件夹
        if os.path.isdir(item_path):
            # 查找子文件夹下的所有md文件
            md_files = glob.glob(os.path.join(item_path, '*.md'))
            
            # 复制每个md文件到输出路径
            for md_file in md_files:
                # 获取文件名
                filename = os.path.basename(md_file)
                
                # 直接使用原始文件名，不添加前缀
                output_file = os.path.join(output_path, filename)
                # 复制文件
                shutil.copy2(md_file, output_file)
                processed_files.append(output_file)
                
                print(f"已处理文件: {md_file} -> {output_file}")
    
    print(f"总共处理了 {len(processed_files)} 个md文件")
    print(f"所有文件已保存到: {output_path}")
    
    return processed_files

# 使用示例
if __name__ == "__main__":
    input_dir = "/home/sk/MinerU/OpenDataLab___OmniDocBench/docling_result"
    output_dir = "/home/sk/MinerU/OpenDataLab___OmniDocBench/extracted_md_docling"
    
    result = process(input_dir, output_dir)
