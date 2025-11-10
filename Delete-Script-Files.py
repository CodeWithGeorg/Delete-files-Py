import os

def delete_image():
    print("=== Image File Deleter ===")
    
    # Ask for extension (png, jpg, jpeg, etc.)
    ext = input("Enter image extension (e.g., png, jpg, jpeg): ").lower().strip()
    
    # List all files with that extension
    images = [f for f in os.listdir() if f.lower().endswith("." + ext)]
    
    if not images:
        print(f"No .{ext} files found in this folder.")
        return
    
    print("\nFound the following image files:")
    for i, img in enumerate(images, 1):
        print(f"{i}. {img}")
    
    try:
        choice = int(input("\nEnter the number of the image to delete: "))
        file_to_delete = images[choice - 1]
    except:
        print("Invalid choice!")
        return
    
    confirm = input(f"Are you sure you want to delete '{file_to_delete}'? (yes/no): ").lower()
    
    if confirm == "yes":
        try:
            os.remove(file_to_delete)
            print(f"✅ '{file_to_delete}' has been deleted successfully.")
        except Exception as e:
            print(f"❌ Error deleting file: {e}")
    else:
        print("❎ Delete operation cancelled.")

if __name__ == "__main__":
    delete_image()
