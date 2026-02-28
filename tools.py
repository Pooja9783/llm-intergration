import os

def read_all_resumes(folder_path="resumes"):
    files = os.listdir(folder_path)
    resume_files = [f for f in files if f.endswith(".txt")]
    return resume_files


def find_resumes_with_keyword(keyword, folder_path="resumes"):
    matched_files = []

    for file in os.listdir(folder_path):
        if file.endswith(".txt"):
            with open(os.path.join(folder_path, file), "r", encoding="utf-8") as f:
                content = f.read()
                if keyword.lower() in content.lower():
                    matched_files.append(file)

    return matched_files


def read_resume_content(file_name, folder_path="resumes"):
    with open(os.path.join(folder_path, file_name), "r", encoding="utf-8") as f:
        return f.read()


def create_summary_file(file_name, summary_text, output_folder="summaries"):
    os.makedirs(output_folder, exist_ok=True)

    output_path = os.path.join(output_folder, f"summary_{file_name}")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(summary_text)

    return f"Summary saved at {output_path}"