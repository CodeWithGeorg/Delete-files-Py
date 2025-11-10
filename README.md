# 🖼️ Image File Deleter

A simple Python script that helps users **find and delete image files** (such as `.png`, `.jpg`, `.jpeg`, etc.) from the current directory.  
It lists all available images of a chosen file type, allows the user to select one, and confirms before deleting it.

---

## 🔧 Features

- Search for images by extension (e.g., `png`, `jpg`, `jpeg`)
- Automatically lists matching files in the folder
- User selects which image to delete by number
- Confirmation prompt to prevent accidental deletion
- Handles invalid input safely

---

## 📦 Requirements

- Python 3.x installed on your machine

---

## 🚀 How to Use

1. Clone or download this repository.
2. Place the script inside the folder containing your images.
3. Run the script using:

```bash
python Delete-Script-File.py
```

## Example of an output

Enter image extension (e.g., png, jpg, jpeg): png

Found the following image files:
1. picture.png
2. logo.png

Enter the number of the image to delete: 1
Are you sure you want to delete 'picture.png'? (yes/no): yes
✅ 'picture.png' has been deleted successfully.


