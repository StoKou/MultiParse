from pix2text import Pix2Text
import os
import glob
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
        # 初始化Pix2Text
        p2t = Pix2Text.from_config()
        
        # 识别PDF
        doc = p2t.recognize_pdf(pdf_file)
        
        # 保存为markdown
        try:
            doc.to_markdown(pdf_output_dir)
            print(f"  Markdown结果已保存到: {pdf_output_dir}")
        except Exception as e:
            print(f"  保存Markdown时出错: {e}")
            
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
    process("/home/sk/MinerU/OpenDataLab___OmniDocBench/pdfs", "/home/sk/MinerU/OpenDataLab___OmniDocBench/p2t_result", max_workers=1)