import os
import shutil
source_folder=r"C:\Users\LENOVO\Downloads"

def organize_folder(source_folder):
    
    path = source_folder
    dir_list = os.listdir(path) 
    print("Files and directories in '", path, "' :") 
    print(dir_list)

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg ",".heic"],
        "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xls", ".xlsx", ".csv"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv"],
        "Music": [".mp3", ".wav", ".m4a", ".flac"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Programs": [".exe", ".msi", ".bat", ".sh"],
        "Code": [".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".json"]
    }
    for item in dir_list:
        if os.path.isdir(os.path.join(path, item)):  # skip folders
         continue
        name,ext=os.path.splitext(item)
        for key in file_types: 
            for ext_type in file_types[key]:
                if(ext.lower()==ext_type):
                 print(f"item : {item} ----- ext : {ext} ----- key :{key}")
                 if not os.path.exists(path+"/"+key):
                    os.makedirs(path+"/"+key)
                 src = path + "/" + item
                 dst = path + "/" + key + "/" + item

                 # check if file still exists before moving
                 if not os.path.exists(src):
                    print(f"❌ File not found: {src}")
                    continue

                 try:
                    shutil.move(src, dst)
                 except Exception as e:
                    print(f"⚠️ Could not move {item}: {e}")         
                # shutil.move(path+"/"+item,path+"/"+key+"/"+item)
