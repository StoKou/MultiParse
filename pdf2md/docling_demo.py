import pathlib
import json
import os
import glob
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
# https://blog.csdn.net/qq_28611929/article/details/149349785?spm=1001.2014.3001.5502
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
from docling.document_converter import PdfFormatOption, DocumentConverter, ImageFormatOption, PowerpointFormatOption, WordFormatOption, ExcelFormatOption, HTMLFormatOption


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
        # 指定模型路径
        easyocr_model_storage_directory = '/home/sk/docling-models/EasyOcr'    # 使用绝对路径
        # 指定OCR模型
        easyocr_options = EasyOcrOptions()
        # 可以不设置，默认语言：["fr", "de", "es", "en"]
        easyocr_options.lang = ['ch_sim','en']    # 中英文
        easyocr_options.model_storage_directory = easyocr_model_storage_directory
         
        artifacts_path = "/home/sk/docling-models/ds4sd--docling-models"               # 使用绝对路径
        pipeline_options = PdfPipelineOptions(artifacts_path=artifacts_path)
        # 设置支持OCR
        pipeline_options.do_ocr = True
        # 设置支持表结构
        pipeline_options.do_table_structure = True
         
        # 指定OCR模型
        pipeline_options.ocr_options = easyocr_options

        converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options),
                # InputFormat.IMAGE: ImageFormatOption(pipeline_options=pipeline_options),
                # InputFormat.PPTX: PowerpointFormatOption(pipeline_options=pipeline_options),
                # InputFormat.DOCX: WordFormatOption(pipeline_options=pipeline_options),
                # InputFormat.XLSX: ExcelFormatOption(pipeline_options=pipeline_options),
                # InputFormat.HTML: HTMLFormatOption(pipeline_options=pipeline_options)
            }
        )

        result = converter.convert(pdf_file)

        # 保存为markdown文件
        try:
            markdown_content = result.document.export_to_markdown()
            md_output_file = os.path.join(pdf_output_dir, f"{pdf_name}.md")
            with open(md_output_file, "w", encoding="utf-8") as f:
                f.write(markdown_content)
            print(f"  Markdown结果已保存到: {md_output_file}")
        except Exception as e:
            print(f"  保存Markdown时出错: {e}")

        # 保存为json文件
        try:
            json_content = result.document.export_to_dict()
            json_output_file = os.path.join(pdf_output_dir, f"{pdf_name}.json")
            with open(json_output_file, "w", encoding="utf-8") as f:
                json.dump(json_content, f, ensure_ascii=False, indent=2, default=str)
            print(f"  JSON结果已保存到: {json_output_file}")
        except Exception as e:
            print(f"  保存JSON时出错: {e}")
            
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
    process("/home/sk/MinerU/OpenDataLab___OmniDocBench/pdfs", "/home/sk/MinerU/OpenDataLab___OmniDocBench/docling_result", max_workers=1)