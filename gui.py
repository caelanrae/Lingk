import tkinter as tk
#import folderHook 

root = tk.Tk()
canvas = tk.Canvas(root, width=960, height=720)

# WINDOW
root.geometry("960x720")
root.title("Lingk_gui_V1")
root.resizable(False, False)
canvas.pack()

# BACKGROUND
canvas.create_rectangle(-1, -1, 961, 721, outline = "", fill = "#919191")

# FOLDERS
canvas.create_rectangle(66.48, 94.638, 307.4954, 114.2787, outline="", fill="#c7c7c7")
canvas.create_text(187, 104.4584, text="FOLDER 1", font=('Arial', 7), fill="black", anchor="center")
canvas.create_rectangle(652.5046, 94.638, 893.52, 114.2787, outline = "", fill = "#c7c7c7")
canvas.create_text(773.0123, 104.4584, text="FOLDER 2", font=('Arial', 7), fill="black", anchor="center")
canvas.create_rectangle(66.48, 114.2787, 307.4954, 504.2458, outline = "", fill = "#a9a9a9")
canvas.create_rectangle(652.5046, 114.2787, 893.52, 504.2458, outline = "", fill = "#a9a9a9")

# MIDDLE WINDOWS
canvas.create_rectangle(368.9983, 69.838, 612.4873, 287.4623, outline = "", fill = "#111111")
canvas.create_rectangle(368.9983, 311.6237, 612.4873, 529.248, outline = "", fill = "#111111")

# SCROLLBARS
sbBlackTop = canvas.create_rectangle(332.9258, 102.3838, 351.0859, 254.9166, outline = "", fill = "#111111")
sbBlackBottom = canvas.create_rectangle(332.9258, 344.1695, 351.0859, 496.7023, outline = "", fill = "#111111")
sbTop = canvas.create_rectangle(336.3014, 160.645, 347.7103, 196.6554, outline = "", fill = "#d4d4d4")
sbBottonm = canvas.create_rectangle(336.3014, 402.4307, 347.7103, 438.4411, outline = "", fill = "#d4d4d4")

# BOTTOM WINDOW
canvas.create_rectangle(66.48, 548.448, 893.52, 675.48, outline = "#b0b0b0", fill = "")


scroll_data = {
    "scrollbar": None,
    "startY": 0,
}

def mPress(event):
    x, y = event.x, event.y
    coords = canvas.coords(sbTop)
    if coords[0] <= x <= coords[2] and coords[1] <= y <= coords[3]:
        scroll_data["scrollbar"] = sbTop
        scroll_data["startY"] = y

def mDragging(event):
    if scroll_data["scrollbar"]:
        dy = event.y - scroll_data["startY"]

        sbTopCoords = canvas.coords(sbTop)
        sbBlackCoords = canvas.coords(sbBlackTop)

        # Horizontal gap becomes vertical padding
        border = sbTopCoords[0] - sbBlackCoords[0]
        top_limit = sbBlackCoords[1] + border
        bottom_limit = sbBlackCoords[3] - (sbTopCoords[3] - sbTopCoords[1]) - border

        # Compute potential new position
        new_y1 = sbTopCoords[1] + dy
        new_y2 = sbTopCoords[3] + dy

        # Clamp within vertical range
        if new_y1 < top_limit:
            dy = top_limit - sbTopCoords[1]
        elif new_y2 > bottom_limit + (sbTopCoords[3] - sbTopCoords[1]):
            dy = bottom_limit - sbTopCoords[1]

        # Move and update
        canvas.move(scroll_data["scrollbar"], 0, dy)
        scroll_data["startY"] = event.y

        print("Dragging. event.y:", event.y, "dy:", dy)



def mRelease(event):
    scroll_data["scrollbar"] = None
    
canvas.bind("<ButtonPress-1>", mPress)
canvas.bind("<B1-Motion>", mDragging)
canvas.bind("<ButtonRelease-1>", mRelease)

root.mainloop() 

 