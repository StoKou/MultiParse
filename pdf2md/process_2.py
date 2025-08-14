import os
import shutil
from pathlib import Path

def process_md_files(input_folder, output_folder):
    """
    处理输入文件夹中的md文件，将其重命名为子文件夹名称并保存到输出文件夹
    
    Args:
        input_folder (str): 输入文件夹路径
        output_folder (str): 输出文件夹路径
    """
    # 确保输入文件夹存在
    if not os.path.exists(input_folder):
        print(f"错误：输入文件夹 {input_folder} 不存在")
        return
    
    # 创建输出文件夹（如果不存在）
    os.makedirs(output_folder, exist_ok=True)
    
    # 遍历输入文件夹下的所有子文件夹
    for item in os.listdir(input_folder):
        subfolder_path = os.path.join(input_folder, item)
        
        # 确保是文件夹
        if not os.path.isdir(subfolder_path):
            continue
            
        print(f"处理子文件夹: {item}")
        
        # 在子文件夹中查找md文件
        md_files = []
        for file in os.listdir(subfolder_path):
            if file.lower().endswith('.md'):
                md_files.append(file)
        
        if not md_files:
            print(f"  警告：在子文件夹 {item} 中未找到md文件")
            continue
        
        if len(md_files) > 1:
            print(f"  警告：在子文件夹 {item} 中找到多个md文件，将处理第一个: {md_files[0]}")
        
        # 处理第一个找到的md文件
        original_md_file = os.path.join(subfolder_path, md_files[0])
        new_md_filename = f"{item}.md"
        output_md_file = os.path.join(output_folder, new_md_filename)
        
        try:
            # 复制文件到输出文件夹并重命名
            shutil.copy2(original_md_file, output_md_file)
            print(f"  成功：{md_files[0]} -> {new_md_filename}")
        except Exception as e:
            print(f"  错误：处理文件 {md_files[0]} 时出错: {str(e)}")

# 使用示例
if __name__ == "__main__":
    # 替换为你的实际路径
    input_folder = "/home/sk/MinerU/OpenDataLab___OmniDocBench/p2t_result"
    output_folder = "/home/sk/MinerU/OpenDataLab___OmniDocBench/extracted_md_p2t"
    
    process_md_files(input_folder, output_folder)
