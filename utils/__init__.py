import subprocess
import json

def run_termux_command(command: list) -> dict:
    """
    Executes a Termux command and returns its output, with comprehensive error handling.

    Args:
        command: A list of strings representing the command and its arguments.
                 For example: ["termux-toast", "Hello from Python!"]
                 Or: ["ls", "-l", "/data/data/com.termux/files/home"]

    Returns:
        A dictionary containing the following keys:
        - "success": True if the command executed successfully, False otherwise.
        - "stdout": The standard output of the command (string).
        - "stderr": The standard error of the command (string).
        - "returncode": The exit code of the command (integer).
        - "error_message": A description of the error if success is False (string).
                           (e.g., "Command not found", "Permission denied", "Timeout")

    Raises:
        TypeError: If the 'command' argument is not a list.
        ValueError: If the 'command' list is empty.
    """
    if not isinstance(command, list):
        raise TypeError("The 'command' argument must be a list of strings.")
    if not command:
        raise ValueError("The 'command' list cannot be empty.")
    if not all(isinstance(arg, str) for arg in command):
        raise TypeError("All elements in the 'command' list must be strings.")

    try:
        # Using subprocess.run for a more modern and robust approach.
        # capture_output=True captures stdout and stderr.
        # text=True decodes stdout and stderr as text (using default encoding, usually UTF-8).
        # check=False prevents subprocess.run from raising CalledProcessError for non-zero exit codes.
        # timeout can be added to prevent commands from hanging indefinitely.
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
            timeout=60 # Example: set a timeout of 60 seconds
        )
        if result.returncode == 0:
            return {
                "success": True,
                "stdout": json.loads(result.stdout),
                "stderr": result.stderr,
                "returncode": result.returncode,
                "error_message": None
            }
        else:
            # Command executed but returned a non-zero exit code (indicating an error)
            error_message = f"Command failed with exit code {result.returncode}. "
            if result.stderr:
                error_message += f"Error: {result.stderr.strip()}"
            elif result.stdout:
                # Sometimes error messages are printed to stdout
                error_message += f"Output: {result.stdout.strip()}"

            return {
                "success": False,
                "stdout": result.stdout.strip(),
                "stderr": result.stderr.strip(),
                "returncode": result.returncode,
                "error_message": error_message
            }

    except FileNotFoundError:
        return {
            "success": False,
            "stdout": "",
            "stderr": "",
            "returncode": -1, # Custom code for FileNotFoundError
            "error_message": f"Command '{command[0]}' not found. Ensure it's installed and in Termux PATH."
        }
    except subprocess.TimeoutExpired as e:
        return {
            "success": False,
            "stdout": e.stdout.decode('utf-8').strip() if e.stdout else "",
            "stderr": e.stderr.decode('utf-8').strip() if e.stderr else "",
            "returncode": e.returncode if e.returncode is not None else -2, # Custom code for Timeout
            "error_message": f"Command '{' '.join(command)}' timed out after {e.timeout} seconds."
        }
    except Exception as e:
        # Catch any other unexpected exceptions during subprocess execution
        return {
            "success": False,
            "stdout": "",
            "stderr": "",
            "returncode": -3, # Custom code for generic execution error
            "error_message": f"An unexpected error occurred during command execution: {str(e)}"
        }
