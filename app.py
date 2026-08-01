from gui import ColorRecognitionApp

def main():
    """
    Main entry point for the Color Recognition System.
    Initializes and starts the GUI application.
    """
    app = ColorRecognitionApp()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()

if __name__ == "__main__":
    main()
