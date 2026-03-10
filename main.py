import time
from app.monitor import list_files
from app.analyzer import analyze_file
from app.logger import log_event
from config.config import CHECK_INTERVAL

print("Cloud Storage Monitor Started")

known_files = set(list_files())


while True:
    time.sleep(CHECK_INTERVAL)
    current_files = set(list_files())
    new_files = current_files - known_files
    deleted_files = known_files - current_files
    print("Known:", known_files)
    print("Current:", current_files)
    if new_files:
        for file in new_files:
            file_type = analyze_file(file)

            message = f"New File Detected: {file} | Type: {file_type}"
            print(message)
            log_event(message)

    if deleted_files:
        for file in deleted_files:
            message = f"File Deleted: {file}"
            print(message)
            log_event(message)

    

    known_files = current_files