import tkinter as tk
from tkinter import ttk


class BaseView(ttk.Frame):
    def __init__(self, master, controller, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.controller = controller
        self.configure_ui()

    def configure_ui(self):
        raise NotImplementedError("Las subclases deben implementar configure_ui()")