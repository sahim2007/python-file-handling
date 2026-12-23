
from pathlib import Path
import streamlit as st


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="File Manager",
    page_icon="📁",
    layout="wide"
)

BASE_DIR = Path.cwd().resolve()


# ---------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------

def get_safe_path(filename: str) -> Path:
    """Return a safe file path inside the working directory."""

    filename = filename.strip()

    if not filename:
        raise ValueError("Filename cannot be empty.")

    path = (BASE_DIR / filename).resolve()

    if path.parent != BASE_DIR:
        raise ValueError("Access outside the working directory is not allowed.")

    return path


def get_files() -> list[str]:
    """Return all files in the current working directory."""

    return sorted(
        file.name for file in BASE_DIR.iterdir()
        if file.is_file()
    )


def show_file_selector(key: str) -> str:
    """Display existing files and return the selected filename."""

    files = get_files()

    if not files:
        st.info("No files available in the working directory.")
        return ""

    return st.selectbox(
        "Select an existing file",
        files,
        key=key
    )


# ---------------------------------------
# SIDEBAR
# ---------------------------------------

st.sidebar.title("📁 File Manager")
st.sidebar.caption("Python File Handling CRUD Application")

operation = st.sidebar.radio(
    "Choose an operation",
    ["🏠 Dashboard", "Create", "Read", "Update", "Delete"]
)

st.sidebar.divider()

st.sidebar.subheader("Working Directory")

st.sidebar.caption(str(BASE_DIR))

files = get_files()

st.sidebar.write(f"**Total files: {len(files)}**")

if files:
    for file in files:
        if st.sidebar.button(
            f"📄 {file}",
            key=f"file_{file}",
            use_container_width=True
        ):
            st.session_state["selected_file"] = file
            st.rerun()
else:
    st.sidebar.info("No files found.")


# ---------------------------------------
# DASHBOARD
# ---------------------------------------

if operation == "🏠 Dashboard":

    st.title("📁 File Management System")

    st.write(
        "Manage your files easily using Python's pathlib module."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Files", len(files))

    with col2:
        st.metric("Working Directory", "Active")

    st.divider()

    st.subheader("Available Operations")

    c1, c2 = st.columns(2)

    with c1:
        st.info("📄 **Create**\n\nCreate a new text file.")

        st.info("📖 **Read**\n\nView existing file contents.")

    with c2:
        st.warning("✏️ **Update**\n\nRename, append or overwrite files.")

        st.error("🗑️ **Delete**\n\nRemove an existing file.")

    st.subheader("Files in Working Directory")

    if files:
        for file in files:
            st.write(f"📄 {file}")
    else:
        st.info("Your working directory is empty.")


# ---------------------------------------
# CREATE FILE
# ---------------------------------------

elif operation == "Create":

    st.title("📄 Create New File")

    st.write("Create a new file and add content to it.")

    filename = st.text_input(
        "Enter filename",
        placeholder="example.txt"
    )

    content = st.text_area(
        "Enter file content",
        height=200,
        placeholder="Write something here..."
    )

    if st.button("Create File", type="primary"):

        try:
            path = get_safe_path(filename)

            if path.exists():
                st.warning("A file or folder with this name already exists.")

            else:
                with path.open("x", encoding="utf-8") as f:
                    f.write(content)

                st.success(f"File '{filename}' created successfully!")

        except ValueError as err:
            st.error(str(err))

        except OSError as err:
            st.error(f"Unable to create file: {err}")


# ---------------------------------------
# READ FILE
# ---------------------------------------

elif operation == "Read":

    st.title("📖 Read File")

    st.write("Select an existing file to view its contents.")

    selected = show_file_selector("read_select")

    filename = st.text_input(
        "Filename",
        value=st.session_state.get("selected_file", ""),
        key="read_filename"
    )

    if st.button("Read File", type="primary"):

        try:
            path = get_safe_path(filename)

            if not path.is_file():
                st.error("File does not exist.")

            else:
                content = path.read_text(encoding="utf-8")

                st.success("File read successfully!")

                st.subheader("File Content")

                st.code(content, language="text")

                st.download_button(
                    label="⬇️ Download File",
                    data=content.encode("utf-8"),
                    file_name=path.name,
                    mime="text/plain"
                )

        except ValueError as err:
            st.error(str(err))

        except OSError as err:
            st.error(f"Unable to read file: {err}")


# ---------------------------------------
# UPDATE FILE
# ---------------------------------------

elif operation == "Update":

    st.title("✏️ Update File")

    st.write("Choose a file and select an update operation.")

    selected = show_file_selector("update_select")

    filename = st.text_input(
        "Filename",
        value=st.session_state.get("selected_file", ""),
        key="update_filename"
    )

    st.divider()

    tab1, tab2, tab3 = st.tabs(
        ["Rename", "Append", "Overwrite"]
    )

    # RENAME
    with tab1:

        st.subheader("Rename File")

        newname = st.text_input(
            "Enter new filename",
            key="rename_input"
        )

        if st.button("Rename File", key="rename_btn"):

            try:
                path = get_safe_path(filename)
                new_path = get_safe_path(newname)

                if not path.is_file():
                    st.error("Original file does not exist.")

                elif new_path.exists():
                    st.warning("A file or folder with the new name already exists.")

                else:
                    path.rename(new_path)
                    st.success("File renamed successfully!")

            except ValueError as err:
                st.error(str(err))

            except OSError as err:
                st.error(f"Unable to rename file: {err}")

    # APPEND
    with tab2:

        st.subheader("Append Content")

        append_content = st.text_area(
            "Enter content to append",
            height=150,
            key="append_content"
        )

        if st.button("Append Content", key="append_btn"):

            try:
                path = get_safe_path(filename)

                if not path.is_file():
                    st.error("File does not exist.")

                else:
                    old_content = path.read_text(encoding="utf-8")

                    separator = (
                        "\n"
                        if old_content and not old_content.endswith("\n")
                        else ""
                    )

                    with path.open("a", encoding="utf-8") as f:
                        f.write(separator + append_content)

                    st.success("Content appended successfully!")

            except ValueError as err:
                st.error(str(err))

            except OSError as err:
                st.error(f"Unable to append content: {err}")

    # OVERWRITE
    with tab3:

        st.subheader("Overwrite File")

        overwrite_content = st.text_area(
            "Enter new content",
            height=150,
            key="overwrite_content"
        )

        confirm_overwrite = st.checkbox(
            "I confirm that I want to replace the existing content."
        )

        if st.button("Overwrite File", key="overwrite_btn"):

            try:
                path = get_safe_path(filename)

                if not path.is_file():
                    st.error("File does not exist.")

                elif not confirm_overwrite:
                    st.warning("Please confirm before overwriting.")

                else:
                    path.write_text(
                        overwrite_content,
                        encoding="utf-8"
                    )

                    st.success("File overwritten successfully!")

            except ValueError as err:
                st.error(str(err))

            except OSError as err:
                st.error(f"Unable to overwrite file: {err}")


# ---------------------------------------
# DELETE FILE
# ---------------------------------------

elif operation == "Delete":

    st.title("🗑️ Delete File")

    st.write("Select the file you want to delete.")

    selected = show_file_selector("delete_select")

    filename = st.text_input(
        "Filename",
        value=st.session_state.get("selected_file", ""),
        key="delete_filename"
    )

    st.warning(
        "Warning: Deleting a file is permanent. "
        "Make sure you select the correct file."
    )

    confirm_delete = st.checkbox(
        "I understand and confirm that I want to delete this file."
    )

    if st.button("Delete File", type="primary"):

        try:
            path = get_safe_path(filename)

            if not path.is_file():
                st.error("File does not exist.")

            elif not confirm_delete:
                st.warning("Please confirm before deleting the file.")

            else:
                path.unlink()

                st.success("File deleted successfully!")

        except ValueError as err:
            st.error(str(err))

        except OSError as err:
            st.error(f"Unable to delete file: {err}")
