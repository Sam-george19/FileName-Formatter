"""Created by Samuel George

Purpose of program: In order to iterate through folders with
a multitude of videos and shorten the names of each of these
files in a distinct way. This is to ensure the usage of
these videos in concern to the AI model pathing.
"""

import os

months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


#def findMVI(starting_position): Will soon be able to begin at a location and continue to recursively move through each file


def rename_video_files(folder_path):
    """
    Renames video files in a specified folder with a regular prefix (MVI_####) and date created.

    Args:
        folder_path (str): The path to the folder containing video files.
        new_prefix (str): The prefix to add to the new filenames.
        start_number (int): The starting number for sequential numbering.
    """
    contents = os.listdir(folder_path)

    for file in contents:
        if file.startswith(".") or not file.startswith("MVI_"):
            continue

        currentPath = os.path.join(folder_path, file)
        datePart = preserveDate(file)

        originalMVI = file[4:8]  # assumes MVI_#### format

        if datePart == "":
            newName = f"MVI_{originalMVI}"
        else:
            newName = f"MVI_{originalMVI} {datePart}"

        newPath = os.path.join(folder_path, newName)
        os.rename(currentPath, newPath)


def preserveDate(fileName):
    """
    Find and ensure the date at the end of the name stays
    within the new name provided.

    Args:
        fileName: The current file being looked at.
    """
    nameOnly, _ = os.path.splitext(fileName) #gets rid of the file extension for naming purpose

    lowerName = nameOnly.lower()
    startingIndex = None
    for month in months:
        if month.lower() in lowerName:
            startingIndex = lowerName.find(month.lower())
            break

    if startingIndex is None:
        return ""

    return nameOnly[startingIndex:]




# Example usage:
# Replace 'path/to/your/video/folder' with the actual path

rename_video_files('/Users/samgeorge/Desktop/VideoData 2/Chimpanzee-Video/January 25 (memory card # 7 MP4)')
#MVI0121 Evans adult male VD descent forage flower leaves Pteygota mildbarediiArb LB east (centra_) laser July 4 2020.txt
