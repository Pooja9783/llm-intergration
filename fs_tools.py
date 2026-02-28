import os
import datetime

# PDF support
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

# DOCX support
try:
    from docx import Document
except ImportError:
    Document = None


# ---------------------------------------------------
# 1️⃣ READ FILE
# ---------------------------------------------------
def read_file(filepath: str) -> dict:
    try:
        if not os.path.exists(filepath):
            return {"success": False, "error": "File does not exist"}

        extension = os.path.splitext(filepath)[1].lower()
        content = ""

        # TXT
        if extension == ".txt":
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

        # PDF
        elif extension == ".pdf":
            if PyPDF2 is None:
                return {"success": False, "error": "PyPDF2 not installed"}

            with open(filepath, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    content += page.extract_text() or ""

        # DOCX
        elif extension == ".docx":
            if Document is None:
                return {"success": False, "error": "python-docx not installed"}

            doc = Document(filepath)
            content = "\n".join([para.text for para in doc.paragraphs])

        else:
            return {"success": False, "error": "Unsupported file type"}

        metadata = {
            "filename": os.path.basename(filepath),
            "extension": extension,
            "size_bytes": os.path.getsize(filepath),
            "modified_time": datetime.datetime.fromtimestamp(
                os.path.getmtime(filepath)
            ).isoformat()
        }

        return {
            "success": True,
            "content": content,
            "metadata": metadata
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


# ---------------------------------------------------
# 2️⃣ LIST FILES
# ---------------------------------------------------
def list_files(directory: str, extension: str = None) -> list:
    try:
        if not os.path.isdir(directory):
            return []

        files_data = []

        for filename in os.listdir(directory):
            filepath = os.path.join(directory, filename)

            if os.path.isfile(filepath):

                if extension and not filename.lower().endswith(extension.lower()):
                    continue

                files_data.append({
                    "filename": filename,
                    "size_bytes": os.path.getsize(filepath),
                    "modified_time": datetime.datetime.fromtimestamp(
                        os.path.getmtime(filepath)
                    ).isoformat()
                })

        return files_data

    except Exception:
        return []


# ---------------------------------------------------
# 3️⃣ WRITE FILE
# ---------------------------------------------------
def write_file(filepath: str, content: str) -> dict:
    try:
        directory = os.path.dirname(filepath)

        if directory and not os.path.exists(directory):
            os.makedirs(directory)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "success": True,
            "message": "File written successfully",
            "filepath": os.path.abspath(filepath)
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


# ---------------------------------------------------
# 4️⃣ SEARCH IN FILE
# ---------------------------------------------------
def search_in_file(filepath: str, keyword: str) -> dict:
    file_data = read_file(filepath)

    if not file_data.get("success"):
        return file_data

    content = file_data["content"]
    content_lower = content.lower()
    keyword_lower = keyword.lower()

    matches = []
    index = 0

    while True:
        index = content_lower.find(keyword_lower, index)

        if index == -1:
            break

        start = max(index - 30, 0)
        end = min(index + len(keyword) + 30, len(content))

        matches.append({
            "position": index,
            "context": content[start:end]
        })

        index += len(keyword)

    return {
        "success": True,
        "total_matches": len(matches),
        "matches": matches
    }