import requests
import json
import os
import glob
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

def process_single_pdf(pdf_file, output_dir):
    """
    处理单个PDF文件
    """
    # 获取PDF文件名（不含扩展名）
    pdf_name = os.path.splitext(os.path.basename(pdf_file))[0]
    print(f"正在处理: {pdf_name}.pdf")
    
    # 为该PDF创建输出文件夹
    pdf_output_dir = os.path.join(output_dir, pdf_name)
    os.makedirs(pdf_output_dir, exist_ok=True)
    
    try:
        # 准备请求数据
        post_data = {
            'filepath': pdf_file,
            "output_format": "markdown"
        }
        
        # 发送请求
        result = requests.post("http://localhost:8001/marker", data=json.dumps(post_data)).json()
        
        # 保存完整的JSON结果
        json_file = os.path.join(pdf_output_dir, f"{pdf_name}.json")
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"  JSON结果已保存到: {json_file}")
        
        # 保存Markdown结果（从output字段提取）
        if 'output' in result:
            md_file = os.path.join(pdf_output_dir, f"{pdf_name}.md")
            with open(md_file, "w", encoding="utf-8") as f:
                f.write(result['output'])
            print(f"  Markdown结果已保存到: {md_file}")
        else:
            print(f"  警告: {pdf_name}.pdf 的返回结果中没有'output'字段")
            
        return f"✓ 成功处理: {pdf_name}.pdf"
        
    except Exception as e:
        error_msg = f"✗ 处理文件 {pdf_name}.pdf 时出错: {e}"
        print(f"  {error_msg}")
        return error_msg

def process(input_dir, output_dir, max_workers=4):
    """
    批量处理PDF文件（多线程版本）
    
    参数:
    input_dir: 输入目录路径，包含PDF文件
    output_dir: 输出目录路径
    max_workers: 最大线程数，默认为4
    """
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    # 查找输入目录下的所有PDF文件
    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
    
    if not pdf_files:
        print(f"在目录 {input_dir} 中未找到PDF文件")
        return
    
    print(f"找到 {len(pdf_files)} 个PDF文件，使用 {max_workers} 个线程开始处理...")
    print("-" * 50)
    
    # 使用线程池处理文件
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # 提交所有任务
        future_to_pdf = {
            executor.submit(process_single_pdf, pdf_file, output_dir): pdf_file 
            for pdf_file in pdf_files
        }
        
        # 收集结果
        completed = 0
        for future in as_completed(future_to_pdf):
            completed += 1
            result = future.result()
            print(f"[{completed}/{len(pdf_files)}] {result}")
    
    print("-" * 50)
    print(f"批量处理完成！共处理 {len(pdf_files)} 个文件")

# 使用示例：
if __name__ == "__main__":
    process("/home/sk/MinerU/OpenDataLab___OmniDocBench/pdfs", "/home/sk/MinerU/OpenDataLab___OmniDocBench/output_ma", max_workers=4)