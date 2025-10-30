import tkinter as tk
from pathlib import Path
import os
import time

class LingkApp:
    def __init__(self):
        self.root = tk.Tk()
        self.canvas = tk.Canvas(self.root, width=960, height=720)
        self.setup_window()
        self.create_ui()
        self.file_items = {}  # Maps canvas item ID to file info
        self.metadata_items = []  # Track metadata text items
        self.load_folder_contents()
        self.setup_events()
        
    def setup_window(self):
        self.root.geometry("960x720")
        self.root.title("Lingk_gui_V1")
        self.root.resizable(False, False)
        self.canvas.pack()
        
    def create_ui(self):
        # BACKGROUND
        self.canvas.create_rectangle(-1, -1, 961, 721, outline="", fill="#919191")
        
        # FOLDER HEADERS
        self.canvas.create_rectangle(66.48, 94.638, 307.4954, 114.2787, outline="", fill="#c7c7c7")
        self.canvas.create_text(187, 104.4584, text="FOLDER 1", font=('Arial', 7), fill="black", anchor="center")
        self.canvas.create_rectangle(652.5046, 94.638, 893.52, 114.2787, outline="", fill="#c7c7c7")
        self.canvas.create_text(773.0123, 104.4584, text="FOLDER 2", font=('Arial', 7), fill="black", anchor="center")
        
        # FOLDER CONTENT AREAS
        self.canvas.create_rectangle(66.48, 114.2787, 307.4954, 504.2458, outline="", fill="#a9a9a9")
        self.canvas.create_rectangle(652.5046, 114.2787, 893.52, 504.2458, outline="", fill="#a9a9a9")
        
        # MIDDLE WINDOWS
        self.canvas.create_rectangle(368.9983, 69.838, 612.4873, 287.4623, outline="", fill="#111111")
        self.canvas.create_rectangle(368.9983, 311.6237, 612.4873, 529.248, outline="", fill="#111111")
        
        # SCROLLBARS
        self.sb_black_top = self.canvas.create_rectangle(332.9258, 102.3838, 351.0859, 254.9166, outline="", fill="#111111")
        self.sb_black_bottom = self.canvas.create_rectangle(332.9258, 344.1695, 351.0859, 496.7023, outline="", fill="#111111")
        self.sb_top = self.canvas.create_rectangle(336.3014, 160.645, 347.7103, 196.6554, outline="", fill="#d4d4d4")
        self.sb_bottom = self.canvas.create_rectangle(336.3014, 402.4307, 347.7103, 438.4411, outline="", fill="#d4d4d4")
        
        # BOTTOM WINDOW
        self.canvas.create_rectangle(66.48, 548.448, 893.52, 675.48, outline="#b0b0b0", fill="")
        
    def get_folder_files(self, folder_path):
        """Get list of .txt files in a folder"""
        try:
            folder = Path(folder_path)
            if folder.exists():
                files = [item.name for item in folder.iterdir() if item.is_file() and item.suffix.lower() == '.txt']
                return files if files else ["No .txt files found"]
            else:
                return [f"Folder not found: {folder_path}"]
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    def load_folder_contents(self):
        """Load and display folder contents"""
        # Use current directory subfolders for testing if original paths don't exist
        folder1_path = "C:/Projects/Code/Lingk/Folder1"
        folder2_path = "C:/Projects/Code/Lingk/Folder2"
        
        # If those don't exist, try current directory
        if not Path(folder1_path).exists():
            folder1_path = "./Folder1"
        if not Path(folder2_path).exists():
            folder2_path = "./Folder2"
            
        # Get file lists
        folder1_files = self.get_folder_files(folder1_path)
        folder2_files = self.get_folder_files(folder2_path)
        
        # Display files in folder 1
        start_y = 125
        for i, filename in enumerate(folder1_files[:20]):
            text_id = self.canvas.create_text(
                75, start_y + (i * 15),
                text=filename,
                font=('Arial', 9),
                fill="#000080",  # Blue color to show it's clickable
                anchor="nw"
            )
            # Store file info
            self.file_items[text_id] = {
                'filename': filename,
                'folder_path': folder1_path,
                'full_path': os.path.join(folder1_path, filename) if not filename.startswith(("No .txt", "Folder not", "Error")) else None
            }
        
        # Display files in folder 2
        for i, filename in enumerate(folder2_files[:20]):
            text_id = self.canvas.create_text(
                660, start_y + (i * 15),
                text=filename,
                font=('Arial', 9),
                fill="#000080",  # Blue color to show it's clickable
                anchor="nw"
            )
            # Store file info
            self.file_items[text_id] = {
                'filename': filename,
                'folder_path': folder2_path,
                'full_path': os.path.join(folder2_path, filename) if not filename.startswith(("No .txt", "Folder not", "Error")) else None
            }
            
        print(f"Loaded {len(self.file_items)} file items")  # Debug
    
    def setup_events(self):
        """Setup all event handlers"""
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        
        self.scroll_data = {"scrollbar": None, "startY": 0}
    
    def on_click(self, event):
        """Handle all clicks - check for file clicks first"""
        x, y = event.x, event.y
        
        # Find what was clicked
        clicked_items = self.canvas.find_overlapping(x-2, y-2, x+2, y+2)
        
        for item in clicked_items:
            if item in self.file_items:
                print(f"Clicked on file: {self.file_items[item]['filename']}")  # Debug
                self.show_metadata(item)
                return
        
        print(f"Clicked at {x}, {y} but no file found")  # Debug
    
    def show_metadata(self, item_id):
        """Display file metadata in bottom window"""
        # Clear previous metadata
        for text_id in self.metadata_items:
            self.canvas.delete(text_id)
        self.metadata_items.clear()
        
        file_info = self.file_items[item_id]
        
        if not file_info['full_path']:
            # Show error message
            text_id = self.canvas.create_text(
                75, 560,
                text=file_info['filename'],
                font=('Arial', 10),
                fill="red",
                anchor="nw"
            )
            self.metadata_items.append(text_id)
            return
        
        try:
            file_path = Path(file_info['full_path'])
            if file_path.exists():
                stat = file_path.stat()
                
                # Prepare metadata
                lines = [
                    f"File: {file_info['filename']}",
                    f"Path: {file_info['full_path']}",
                    f"Size: {self.format_size(stat.st_size)}",
                    f"Modified: {time.ctime(stat.st_mtime)}",
                    f"Created: {time.ctime(stat.st_ctime)}",
                    f"Type: Text File (.txt)"
                ]
                
                # Display each line
                start_y = 560
                for i, line in enumerate(lines):
                    text_id = self.canvas.create_text(
                        75, start_y + (i * 18),
                        text=line,
                        font=('Arial', 9),
                        fill="black",
                        anchor="nw"
                    )
                    self.metadata_items.append(text_id)
            else:
                text_id = self.canvas.create_text(
                    75, 560,
                    text=f"File not found: {file_info['filename']}",
                    font=('Arial', 10),
                    fill="red",
                    anchor="nw"
                )
                self.metadata_items.append(text_id)
                
        except Exception as e:
            text_id = self.canvas.create_text(
                75, 560,
                text=f"Error reading file: {str(e)}",
                font=('Arial', 10),
                fill="red",
                anchor="nw"
            )
            self.metadata_items.append(text_id)
    
    def format_size(self, size_bytes):
        """Convert bytes to readable format"""
        if size_bytes == 0:
            return "0 B"
        size_names = ["B", "KB", "MB", "GB"]
        import math
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_names[i]}"
    
    def on_drag(self, event):
        """Handle scrollbar dragging"""
        if self.scroll_data["scrollbar"]:
            dy = event.y - self.scroll_data["startY"]
            
            if self.scroll_data["scrollbar"] == self.sb_top:
                sb_coords = self.canvas.coords(self.sb_top)
                sb_black_coords = self.canvas.coords(self.sb_black_top)
            else:
                sb_coords = self.canvas.coords(self.sb_bottom)
                sb_black_coords = self.canvas.coords(self.sb_black_bottom)
            
            # Calculate limits
            border = sb_coords[0] - sb_black_coords[0]
            top_limit = sb_black_coords[1] + border
            bottom_limit = sb_black_coords[3] - (sb_coords[3] - sb_coords[1]) - border
            
            # Compute new position
            new_y1 = sb_coords[1] + dy
            new_y2 = sb_coords[3] + dy
            
            # Clamp within limits
            if new_y1 < top_limit:
                dy = top_limit - sb_coords[1]
            elif new_y2 > bottom_limit + (sb_coords[3] - sb_coords[1]):
                dy = bottom_limit - sb_coords[1]
            
            # Move scrollbar
            self.canvas.move(self.scroll_data["scrollbar"], 0, dy)
            self.scroll_data["startY"] = event.y
    
    def on_release(self, event):
        """Handle mouse release"""
        self.scroll_data["scrollbar"] = None
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

# Create and run the application
if __name__ == "__main__":
    app = LingkApp()
    app.run()