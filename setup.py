from cx_Freeze import setup, Executable
import sys

# Files to include in the build
includefiles = ['calc_icon.ico']
excludes = []
packages = []

# Set base for Windows GUI application
base = None
if sys.platform == "win32":
    base = "Win32GUI"

# Define the shortcut table for creating a desktop shortcut
shortcut_table = [
    (
        "DesktopShortcut",  # Shortcut name
        "DesktopFolder",    # Target folder for the shortcut
        "Calculator",       # Shortcut display name
        "TARGETDIR",        # Target directory
        "[TARGETDIR]CALCULATOR_GUI.exe",  # Path to the executable
        None,               # Arguments (none)
        None,               # Description (none)
        None,               # Hotkey (none)
        None,               # Icon (default or specified in executable)
        None,               # Icon index (none)
        None,               # Working directory (none)
        "TARGETDIR",        # Component directory
    )
]

# MSI installer configuration
msi_data = {"Shortcut": shortcut_table}
bdist_msi_options = {'data': msi_data}

# Setup script
setup(
    version="0.1",
    description="Calculator",
    author="Yash Garg",
    name="Calculator",
    options={
        'build_exe': {'include_files': includefiles},
        'bdist_msi': bdist_msi_options,
    },
    executables=[
        Executable(
            script="CALCULATOR_GUI.py",  # Main script to convert to exe
            base=base,                  # Base (Win32GUI for Windows GUI apps)
            icon='calc_icon.ico',       # Icon file for the executable
        )
    ]
)

