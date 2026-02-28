import os
from dotenv import load_dotenv
from google import genai
from fs_tools import read_file, list_files, search_in_file, write_file

load_dotenv()

# ------------------------------
# 1️⃣ Initialize Gemini Client
# ------------------------------
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# ------------------------------
# 2️⃣ Helper Functions for Tools
# ------------------------------

def tool_read_all_resumes():
    folder = "resumes"
    files = list_files(folder)
    return files

def tool_find_resumes_with_keyword(keyword):
    folder = "resumes"
    results = []
    for f in list_files(folder):
        path = os.path.join(folder, f["filename"])
        search_result = search_in_file(path, keyword)
        if search_result["total_matches"] > 0:
            results.append({
                "file": f["filename"],
                "matches": search_result["matches"]
            })
    return results

def tool_create_summary_file(file_name):
    path = os.path.join("resumes", file_name)
    data = read_file(path)
    if not data.get("success"):
        return {"success": False, "error": data.get("error")}
    
    content = data["content"]

    # Prompt for LLM to summarize the resume completely
    prompt = f"""
    Please summarize the following resume fully, preserving all sections and formatting:
    
    {content}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    summary = response.text if hasattr(response, "text") else str(response)

    # Save summary to file
    summary_file = os.path.join("summaries", f"summary_{file_name.replace('.pdf','').replace('.txt','')}.txt")
    write_file(summary_file, summary)

    return {"success": True, "summary_file": summary_file, "summary": summary}

# ------------------------------
# 3️⃣ Main Loop
# ------------------------------
print("Welcome to Resume LLM Assistant!")

while True:
    user_query = input("Ask something: ").strip().lower()

    if user_query in ["exit", "quit"]:
        print("Exiting Resume Assistant...")
        break

    # Decide which tool to call
    if "read all resumes" in user_query:
        result = tool_read_all_resumes()
        print(result)

    elif "find resumes" in user_query and "python" in user_query:
        keyword = "python"
        result = tool_find_resumes_with_keyword(keyword)
        print(result)

    elif "create a summary file" in user_query:
        # Extract file name
        parts = user_query.split()
        file_name = next((p for p in parts if p.endswith((".pdf", ".txt", ".docx"))), None)
        if not file_name:
            print("Please provide a valid file name with extension (.pdf/.txt/.docx)")
            continue

        result = tool_create_summary_file(file_name)
        print(result)

    else:
        print("Sorry, I didn't understand that. Try:")
        print("- Read all resumes in the resumes folder")
        print("- Find resumes mentioning Python experience")
        print("- Create a summary file for resume_john_doe.pdf")