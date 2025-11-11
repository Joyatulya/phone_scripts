The generated script will execute a given Python file from its original location.

# --- Configuration and Argument Parsing ---

# The target directory for the new execution script is now fixed.
TARGET_DIR="/data/data/com.termux/files/home/.termux/tasker"

# Check if the correct number of arguments are provided.
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <python_file_name>"
    echo "  <python_file_name>: The name of the Python file (e.g., my_script.py) located in the current directory."
    echo "  The execution script will be created in: ${TARGET_DIR}"
    exit 1
fi

PYTHON_FILE_NAME="$1"

# --- Validation Checks ---

# 1. Check if the specified Python file exists in the current directory.
if [ ! -f "./${PYTHON_FILE_NAME}" ]; then
    echo "Error: Python file '${PYTHON_FILE_NAME}' not found in the current directory ($(pwd))."
    exit 1
fi

# Get the absolute path of the Python file.
# This ensures the generated script can find the Python file regardless of where it's run from.
PYTHON_FILE_PATH="$(pwd)/${PYTHON_FILE_NAME}"

# 2. Ensure the target directory exists or try to create it.
if [ ! -d "${TARGET_DIR}" ]; then
    echo "Target directory '${TARGET_DIR}' does not exist. Attempting to create it..."
    mkdir -p "${TARGET_DIR}"
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create target directory '${TARGET_DIR}'."
        exit 1
    fi
    # Removed success message for directory creation for reduced logging.
fi

# --- Generate the Executor Script ---

# Define the name for the new execution script.
# We'll prepend 'run_' to the Python file's base name and add a '.sh' extension.
# Example: my_script.py -> run_my_script.sh
EXECUTOR_SCRIPT_BASE_NAME="run_$(basename "${PYTHON_FILE_NAME}" .py).sh"
EXECUTOR_SCRIPT_PATH="${TARGET_DIR}/${EXECUTOR_SCRIPT_BASE_NAME}"

# Content for the new execution script.
# It uses 'python3' by default; you can change this to 'python' or a specific virtual environment path if needed.
# It passes all arguments received by the executor script directly to the Python script.
EXECUTOR_SCRIPT_CONTENT="#!/bin/bash
# This script executes the Python file: ${PYTHON_FILE_PATH}

# Execute the Python script, passing all arguments it received.
python3 \"${PYTHON_FILE_PATH}\" \"\$@\"
"

# Write the content to the new file.
echo "${EXECUTOR_SCRIPT_CONTENT}" > "${EXECUTOR_SCRIPT_PATH}"
if [ $? -ne 0 ]; then
    echo "Error: Failed to write content to '${EXECUTOR_SCRIPT_PATH}'."
    exit 1
fi

# Make the new script executable.
chmod +x "${EXECUTOR_SCRIPT_PATH}"
if [ $? -ne 0 ]; then
    echo "Error: Failed to make '${EXECUTOR_SCRIPT_PATH}' executable."
    exit 1
fi

echo "Successfully created executable script: ${EXECUTOR_SCRIPT_PATH}"
# Removed detailed content echo for reduced logging.
# Removed example usage for reduced logging, as the path is explicitly stated.

