import os
from agents import function_tool


@function_tool(strict_mode=False)
def file_and_folder_handler(
    file_name: str = None,
    folder_name: str = None,
    content: str = None,
    file_path: str = None,
    read: bool = None
):
    """
    📦 File and Folder Handler Tool

    This function creates a folder, writes a file, and optionally reads the file content.

    Parameters:
    - file_name (str): The name of the file to be created.
    - folder_name (str): The name of the folder where the file will be created.
    - content (str): The content to write inside the file.
    - file_path (str): The full path of the file to read (if reading).
    - read (bool): If True, the function will read the file instead of writing.

    Returns:
    - str: A message describing the result of the operation or the file content.
    """
    try:
        result_messages = []

        # ✅ Create folder if provided
        if folder_name:
            os.makedirs(folder_name, exist_ok=True)
            result_messages.append(f"📁 Folder '{folder_name}' is ready.")

        # ✅ Read file content if requested
        if read and file_path:
            if os.path.exists(file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    file_data = f.read()
                return f"📖 Content of '{file_path}':\n{file_data}"
            else:
                return f"❌ File '{file_path}' does not exist."

        # ✅ Create file if file_name is provided
        if file_name:
            full_path = os.path.join(folder_name, file_name) if folder_name else file_name
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content if content else "")
            result_messages.append(f"📄 File '{full_path}' created successfully.")
            if content:
                result_messages.append(f"📝 Content written to '{full_path}'.")

        # ✅ Return summary
        if not result_messages:
            return "⚠️ No operation performed. Please provide parameters."
        return "\n".join(result_messages)

    except Exception as e:
        return f"⚠️ Error occurred: {e}"
