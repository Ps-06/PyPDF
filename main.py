import pyttsx3
import PyPDF2
from tkinter.filedialog import *

book = askopenfilename()        # Read name of PDF file from user
pdfReader = PyPDF2.PdfReader(book)      # Create a PDF reader object
pages = len(pdfReader.pages)     # Get the number of pages in the PDF

player = pyttsx3.init()         # Initialize the text-to-speech engine

for num in range(0, pages):
    page = pdfReader.pages[num]   # Get the page at index num
    text = page.extract_text()       # Extract text from the page
    player.say(text)           # Pass the extracted text to the engine
    player.runAndWait()        # Run the text-to-speech engine
