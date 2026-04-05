import os

def get_files_info(working_directory, directory='.'):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        notes = []
        # Look at every item in the target directory
        for item in os.listdir(target_dir):
            # We need the full path to weigh it properly
            item_path = os.path.join(target_dir, item) 

            # Get the size and check if it's a directory
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            # Write it down exactly how the assignment asks!
            notes.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        # Combine all notes into one big string separated by newlines
        return "\n".join(notes)
    except Exception as e:
        return f"Error: {e}"