import sys
import os
import shutil
import re


''' TODO: MAIN PROGRAM EXECUTABLE '''
def main(argv):
    if len(argv) == 2:
        path = argv[1]
        if os.path.isdir(path):
            documents = find_pdf_directories(path)
            images = find_image_directories(path)
            videos = find_video_directories(path)
            notes = find_note_directories(path)
            metadatas = find_metadata_directories(path)
            miscellaneous = find_miscellaneous_directories(path)
            print(f"\nDocuments: {documents}\n\nImages: {images}\n\nVideos: {videos}\n\nNotes: {notes}\n\nMetadatas: {metadatas}\n\nMiscellaneous Files: {miscellaneous}\n")

            move_files(documents, "./Documents", path)
            move_files(images, "./Images", path)
            move_files(videos, "./Videos", path)
            move_files(notes, "./Notes", path)
            move_files(metadatas, "./Metadata", path)
            move_files(miscellaneous, "./Miscellaneous", path)

        else:
            print(f"Error: '{path}' is not a valid directory.")
    else:
        print("Usage: python catalogue.py <directory_path>")



''' TODO: FIND FILES BASED ON EXTENSIONS '''
def find_pdf_directories(directory):
    documents = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            if name.lower().endswith('.pdf'):
                documents.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(documents)
def find_image_directories(directory):
    image_extensions = ('.png', '.jpg', '.jpeg', '.raw', '.bmp', '.gif', '.tiff', '.webp')
    images = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext in image_extensions:
                images.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(images)

def find_video_directories(directory):
    video_extensions = ('.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv', '.webm', '.mpeg', '.mpg', '.m4v', '.mp3')
    videos = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext in video_extensions:
                videos.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(videos)

def find_note_directories(directory):
    note_extensions = ('.txt', '.md', '.rtf', '.org', '.odt', '.docx', '.pages')
    notes = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext in note_extensions:
                notes.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(notes)

def find_metadata_directories(directory):
    metadata_extensions = (
        '.xls', '.xlsx', '.csv', '.ods', '.tsv', '.db', '.sqlite', '.json', '.xml'
    )
    metadata_dirs = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext in metadata_extensions:
                metadata_dirs.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(metadata_dirs)

def find_miscellaneous_directories(directory):
    known_extensions = {
        '.png', '.jpg', '.jpeg', '.raw', '.bmp', '.gif', '.tiff', '.webp',  # images
        '.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv', '.webm', '.mpeg', '.mpg', '.m4v', '.mp3',  # videos
        '.txt', '.md', '.rtf', '.org', '.odt', '.docx', '.pages',  # notes
        '.xls', '.xlsx', '.csv', '.ods', '.tsv', '.db', '.sqlite', '.json', '.xml',  # metadata
        '.pdf',  # pdfs
        '.ini' # Unwanted
    }
    misc_dirs = set()
    for root, dirs, files in os.walk(directory):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext and ext not in known_extensions:
                misc_dirs.add(os.path.relpath(os.path.join(root, name), directory))
    return sorted(misc_dirs)



''' TODO: FILE MOVER '''
def move_files(file_list, target_folder, base_path):
    # Create the target folder if it doesn't exist
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)
    
    # Regex pattern for "(yyyy_mm_dd nn_nn_nn UTC)"
    pattern = re.compile(r"\(\d{4}_\d{2}_\d{2} \d{2}_\d{2}_\d{2} UTC\)")

    # Remove duplicates by filename
    unique_files = {}
    for rel_path in file_list:
        filename = os.path.basename(rel_path)
        if filename not in unique_files:
            unique_files[filename] = rel_path

    for filename, rel_path in unique_files.items():
        abs_path = os.path.join(base_path, rel_path)
        if pattern.search(filename):
            # Delete the file if it matches the pattern
            if os.path.isfile(abs_path):
                os.remove(abs_path)
                print(f"Deleted {filename} (matched UTC pattern)")
            else:
                print(f"File not found for deletion: {abs_path}")
        elif os.path.isfile(abs_path):
            dest_path = os.path.join(target_folder, filename)
            shutil.move(abs_path, dest_path)
            print(f"Moved {filename} to {dest_path}")
        else:
            print(f"File not found: {abs_path}")



if __name__ == "__main__":
    main(sys.argv)