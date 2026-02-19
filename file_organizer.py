import os
import shutil

def organize_files():
    # Get the current working directory
    current_dir = os.getcwd()

    # Define file extensions for each category
    excel_extensions = ['.xls', '.xlsx','xlsm']
    word_extensions = ['.doc', '.docx']
    pdf_extensions = ['.pdf']
    csv_extensions = ['.csv']
    ppt_extensions = ['.ppt', '.pptx']
    txt_extensions = ['.txt']
    bat_extensions = ['.bat']
    shortcut_extensions = ['.lnk']
    pbix_extensions = ['.pbix']
    svg_extensions=['.svg']
    md_extensions=['.md']
    json_extensions=['.json']

    # Check if 'Monitor' directory exists, create if not
    monitor_dir = os.path.join(current_dir, 'Monitor')
    if not os.path.exists(monitor_dir):
        os.makedirs(monitor_dir)

    # Create subdirectories if they don't exist
    excel_dir = os.path.join(monitor_dir, 'Excel_Files')
    word_dir = os.path.join(monitor_dir, 'Word_Files')
    pdf_dir = os.path.join(monitor_dir, 'PDF_Files')
    csv_dir = os.path.join(monitor_dir, 'CSV_Files')
    ppt_dir = os.path.join(monitor_dir, 'PPT_Files')
    txt_dir = os.path.join(monitor_dir, 'TXT_Files')
    bat_dir = os.path.join(monitor_dir, 'BAT_Files')
    shortcut_dir = os.path.join(monitor_dir, 'Shortcuts')
    pbix_dir = os.path.join(monitor_dir, 'PBIX_Files')
    svg_dir = os.path.join(monitor_dir, 'SVG_Files')
    md_dir = os.path.join(monitor_dir, 'Markdown_Files')
    json_dir = os.path.join(monitor_dir, 'JSON_Files')

    os.makedirs(excel_dir, exist_ok=True)
    os.makedirs(word_dir, exist_ok=True)
    os.makedirs(pdf_dir, exist_ok=True)
    os.makedirs(csv_dir, exist_ok=True)
    os.makedirs(ppt_dir, exist_ok=True)
    os.makedirs(txt_dir, exist_ok=True)
    os.makedirs(bat_dir, exist_ok=True)
    os.makedirs(shortcut_dir, exist_ok=True)
    os.makedirs(pbix_dir, exist_ok=True)
    os.makedirs(svg_dir,exist_ok=True)

    # Scan files in the current directory (non-recursive)
    for filename in os.listdir(current_dir):
        file_path = os.path.join(current_dir, filename)

        # Skip if it's a directory
        if os.path.isdir(file_path):
            continue

        # Check file extension and move accordingly
        if filename.lower().endswith(tuple(excel_extensions)):
            shutil.move(file_path, os.path.join(excel_dir, filename))
            print(f"Moved {filename} to Excel_Files")
        elif filename.lower().endswith(tuple(word_extensions)):
            shutil.move(file_path, os.path.join(word_dir, filename))
            print(f"Moved {filename} to Word_Files")
        elif filename.lower().endswith(tuple(pdf_extensions)):
            shutil.move(file_path, os.path.join(pdf_dir, filename))
            print(f"Moved {filename} to PDF_Files")
        elif filename.lower().endswith(tuple(csv_extensions)):
            shutil.move(file_path, os.path.join(csv_dir, filename))
            print(f"Moved {filename} to CSV_Files")
        elif filename.lower().endswith(tuple(ppt_extensions)):
            shutil.move(file_path, os.path.join(ppt_dir, filename))
            print(f"Moved {filename} to PPT_Files")
        elif filename.lower().endswith(tuple(txt_extensions)):
            shutil.move(file_path, os.path.join(txt_dir, filename))
            print(f"Moved {filename} to TXT_Files")
        elif filename.lower().endswith(tuple(bat_extensions)):
            shutil.move(file_path, os.path.join(bat_dir, filename))
            print(f"Moved {filename} to BAT_Files")
        elif filename.lower().endswith(tuple(shortcut_extensions)):
            shutil.move(file_path, os.path.join(shortcut_dir, filename))
            print(f"Moved {filename} to Shortcuts")
        elif filename.lower().endswith(tuple(pbix_extensions)):
            shutil.move(file_path, os.path.join(pbix_dir, filename))
            print(f"Moved {filename} to PBIX_Files")
        elif filename.lower().endswith(tuple(svg_extensions)):
            shutil.move(file_path, os.path.join(svg_dir, filename))
            print(f"Moved {filename} to SVG_Files")

    # Delete empty folders in the current directory (excluding 'Monitor')
    for item in os.listdir(current_dir):
        item_path = os.path.join(current_dir, item)
        if os.path.isdir(item_path) and item != 'Monitor':
            try:
                os.rmdir(item_path)
                print(f"Deleted empty folder {item}")
            except OSError:
                pass  # Folder is not empty

if __name__ == "__main__":
    organize_files()
