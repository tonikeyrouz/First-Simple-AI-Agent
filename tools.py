from datetime import datetime

import os 

def get_current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d  %H:%M")

def create_file(filename: str, text: str ="") -> str:
    if os.path.exists(filename):
        print("This file already exists")
    else:
        sure = input(f"Are you sure you want to create a file '{filename}'?  (yes/no): ")
        if sure.lower().strip() == 'yes':
            with open(filename, "w", encoding="utf-8") as f:
                f.write(text)
                return f"created{filename}"
        else:
            return "File not created, user said no."

def delete_file(filename: str) -> str:
    if os.path.exists(filename):
        sure = input(f"Are you sure you wanwt to delete '{filename}'?  (yes/no): ")
        if sure.lower().strip() == "yes":
            os.remove(filename)
            return f"'{filename}' has been deleted"
        else:
            return 'File was not deleted, user said no.'

    else:
        return "File does not exist"
        
    
        