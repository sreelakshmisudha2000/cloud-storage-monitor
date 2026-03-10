import os


def analyze_file(file_name):
    file_type = os.path.splitext(file_name)[1]

    if file_type == "":
        file_type = "Unknown"
    return file_type
