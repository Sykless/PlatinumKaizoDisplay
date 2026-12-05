import webbrowser
import tkinter as tk
import ttkbootstrap as ttk

from page import BoxPage

SECTION_COLOR = "#2B2F36"
BUTTON_COLOR = "#191C21"
TEXT_COLOR = "#FFFFFF"
BODY_COLOR = "#E5E7EB"
MUTED_COLOR = "#A0A5AE"
ACCENT_COLOR = "#36C98F"
ACCENT_HOVER = "#45DCA2"
WARNING_COLOR = "#F0A43C"

GUIDE_URL = "https://emi.dev/platinum-kaizo/"
FONT = "Segoe UI"

MARGIN = 24
TEXT_LEFT = 72      # Left position of the texts, after the step numbers
ARROW_SPACE = 50    # Room kept between the texts and the arrow tips


# ======================================================
# INSTALLATION PAGE
# ======================================================
class InstallationPage(BoxPage):
    def __init__(self, parent, statusWidget):
        super().__init__(parent)

        # Widgets pointed by the arrows
        self.statusWidget = statusWidget
        self.folderWidget = self.footerFrame.openFolderButton

        # Vertical position of the steps having an arrow
        self.statusStep = None
        self.folderStep = None

        self.createCanvas()

        # Draw again whenever the page or a pointed widget moves or changes size
        for widget in (self.canvas, self.statusWidget, self.folderWidget):
            widget.bind("<Configure>", lambda event: self.canvas.after_idle(self.draw), add = "+")

        self.canvas.bind("<Map>", lambda event: self.canvas.after_idle(self.draw), add = "+")


    # --------------------------------------------------
    # SCROLLABLE CANVAS
    # --------------------------------------------------
    def createCanvas(self):
        self.content.grid_rowconfigure(0, weight = 1)
        self.content.grid_columnconfigure(0, weight = 1)

        self.canvas = tk.Canvas(self.content, width = 1, height = 1, bg = SECTION_COLOR,
            highlightthickness = 0, borderwidth = 0, yscrollincrement = 20)
        self.canvas.grid(row = 0, column = 0, sticky = "nsew")

        # Style configured by the other pages
        self.scrollbar = ttk.Scrollbar(self.content, orient = "vertical",
            command = self.canvas.yview, style = "Dark.Vertical.TScrollbar")

        self.content.grid_columnconfigure(1, minsize = self.scrollbar.winfo_reqwidth())
        self.canvas.configure(yscrollcommand = self.onScroll)

        # Mouse wheel scrolling
        self.canvas.bind("<Enter>", lambda event: self.canvas.bind_all("<MouseWheel>", self.onMouseWheel))
        self.canvas.bind("<Leave>", lambda event: self.canvas.unbind_all("<MouseWheel>"))

    def onScroll(self, first, last):
        if float(first) <= 0 and float(last) >= 1:
            self.scrollbar.grid_remove()
        else:
            self.scrollbar.grid(row = 0, column = 1, sticky = "ns")
            self.scrollbar.set(first, last)

        # The arrows tips stay on the box edges while scrolling
        self.drawArrows()

    def onMouseWheel(self, event):
        if self.canvas.yview() != (0.0, 1.0):
            self.canvas.yview_scroll(int(-event.delta / 120), "units")


    # --------------------------------------------------
    # CONTENT
    # --------------------------------------------------
    # Horizontal center of a widget, relative to the canvas
    def getTargetX(self, widget):
        return widget.winfo_rootx() + widget.winfo_width() // 2 - self.canvas.winfo_rootx()

    def draw(self):
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        if width <= 1:
            return

        self.canvas.delete("all")

        # Texts stop before the arrows
        leftmostTarget = min(self.getTargetX(self.statusWidget), self.getTargetX(self.folderWidget))
        textWidth = max(250, leftmostTarget - ARROW_SPACE - TEXT_LEFT)

        y = self.addText(MARGIN, 20, "Installation", textWidth, size = 16, style = "bold", color = TEXT_COLOR)

        # Step 1 : DeSmuME setup
        y = self.addStepTitle(y + 20, 1, "Set up DeSmuME (first Lua script only)", textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "If this is your first time attaching a Lua script to DeSmuME, follow "
            "\"Step 4 - Installing the Lua Script\" of the official Platinum Kaizo installation guide. "
            "You only need the part that adds the lua51.dll file.", textWidth)
        y = self.addLink(TEXT_LEFT, y + 6, "Open the installation guide :", GUIDE_URL, textWidth)

        # Step 2 : restart, needed on every first install
        y = self.addStepTitle(y + 24, 2, "Restart DeSmuME (first install)", textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "⚠ Important : on your first install, restart DeSmuME, even if Lua "
            "was already set up.", textWidth, style = "bold", color = WARNING_COLOR)

        # Step 3 : Lua script
        y = self.addStepTitle(y + 24, 3, "Attach the Lua script", textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "In DeSmuME, start the game and open up your save file", textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "Go to Tools > Lua Scripting > New Lua Script Window, then click Browse and\n"
                "select \"PlatinumKaizoDisplay.lua\".", textWidth)
        top = y + 6
        y = self.addText(TEXT_LEFT, top, "The status at the top right should display \"● LUA SCRIPT RUNNING\".",
            textWidth, color = ACCENT_COLOR)
        self.statusStep = self.getArrowStart(top, y)

        # Step 4 : OBS
        y = self.addStepTitle(y + 24, 4, "Add the images to OBS", textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "Images should now be generated. They can be previewed and customized in the other tabs.\n" \
            "Add the ones you want as Image sources in OBS and they will be updated in real time.",
            textWidth)
        y = self.addText(TEXT_LEFT, y + 6, "Pro tip : Blurry images ? Right click on source > Scale Filtering > Point for crispier images !",
            textWidth)
        top = y + 6
        y = self.addText(TEXT_LEFT, top, "You can find your images in the \"OutputImage\" folder", textWidth, color = ACCENT_COLOR)
        self.folderStep = self.getArrowStart(top, y)

        # Troubleshooting
        y = self.addText(MARGIN, y + 28, "Having an issue at any point ? Check the Logs tab to see what could be wrong.\n"
            "Feel free to contact me directly on Discord : @Sykless",
            textWidth + TEXT_LEFT - MARGIN, color = MUTED_COLOR)

        self.canvas.configure(scrollregion = (0, 0, width, max(height, y + 20)))
        self.drawArrows()

    # Add a wrapped text and return its bottom position
    def addText(self, x, y, text, width, size = 10, style = "normal", color = BODY_COLOR):
        item = self.canvas.create_text(x, y, text = text, width = width, anchor = "nw",
            font = (FONT, size, style), fill = color)

        return self.canvas.bbox(item)[3]

    def addStepTitle(self, y, number, title, width):
        bottom = self.addText(TEXT_LEFT, y, title, width, size = 12, style = "bold", color = TEXT_COLOR)
        middle = (y + bottom) // 2

        # Number in a circle, sized after the title to follow the screen scaling
        radius = (bottom - y) // 2 + 3
        center = MARGIN + 16

        self.canvas.create_oval(center - radius, middle - radius, center + radius, middle + radius,
            fill = BUTTON_COLOR, outline = ACCENT_COLOR)
        self.canvas.create_text(center, middle, text = str(number), font = (FONT, 10, "bold"), fill = ACCENT_COLOR)

        return bottom

    # A label followed by its link, only the link is clickable
    def addLink(self, x, y, label, url, width):
        labelBottom = self.addText(x, y, label, width)
        labelRight = self.canvas.bbox(self.canvas.find_all()[-1])[2]

        item = self.canvas.create_text(labelRight + 6, y, text = url, anchor = "nw",
            font = (FONT, 10, "underline"), fill = ACCENT_COLOR)

        def onHover(color, cursor):
            self.canvas.itemconfigure(item, fill = color)
            self.canvas.config(cursor = cursor)

        self.canvas.tag_bind(item, "<Button-1>", lambda event: webbrowser.open(url))
        self.canvas.tag_bind(item, "<Enter>", lambda event: onHover(ACCENT_HOVER, "hand2"))
        self.canvas.tag_bind(item, "<Leave>", lambda event: onHover(ACCENT_COLOR, ""))

        return max(labelBottom, self.canvas.bbox(item)[3])


    # --------------------------------------------------
    # CURVED ARROWS
    # --------------------------------------------------
    # Right after the last added text, vertically centered on it
    def getArrowStart(self, top, bottom):
        lastText = self.canvas.find_all()[-1]
        return self.canvas.bbox(lastText)[2] + 14, (top + bottom) // 2

    def drawArrows(self):
        self.canvas.delete("arrow")

        if self.statusStep is None or self.folderStep is None:
            return

        # Visible area of the canvas
        top = self.canvas.canvasy(0)
        bottom = top + self.canvas.winfo_height()

        self.drawArrow(self.statusStep, self.getTargetX(self.statusWidget), top + 6)
        self.drawArrow(self.folderStep, self.getTargetX(self.folderWidget), bottom - 6)

    def drawArrow(self, start, targetX, targetY):
        startX, startY = start

        # Hidden if there is not enough room to draw a clean curve
        pointsUp = targetY < startY
        distance = startY - targetY if pointsUp else targetY - startY
        visible = self.canvas.canvasy(0) <= startY <= self.canvas.canvasy(0) + self.canvas.winfo_height()

        if not visible or distance < 25 or targetX - startX < 25:
            return

        # The middle point bends the line into a curve
        self.canvas.create_line(startX, startY, targetX, startY, targetX, targetY, smooth = True,
            width = 3, fill = ACCENT_COLOR, capstyle = "round", arrow = "last", arrowshape = (12, 14, 6),
            tags = "arrow")
