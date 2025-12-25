"""
Linear Algebra Applications - Interactive GUI
Professional presentation tool for Linear Algebra concepts
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import sympy as sp
from datetime import datetime
import time

class WelcomeScreen:
    """Professional Welcome Screen with team information"""
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Linear Algebra Applications")
        
        # Make fullscreen
        self.window.state('zoomed')  # Windows fullscreen
        self.window.attributes('-fullscreen', True)  # Cross-platform fullscreen
        
        # Get screen dimensions
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        
        self.window.configure(bg='#0f0c29')
        self.window.overrideredirect(False)  # Keep window controls visible initially
        
        # Gradient background effect
        canvas = tk.Canvas(self.window, width=screen_width, height=screen_height, 
                          bg='#0f0c29', highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True)
        
        # Create gradient rectangles
        colors = ['#0f0c29', '#302b63', '#24243e', '#302b63', '#0f0c29']
        section_height = screen_height // 5
        for i in range(5):
            canvas.create_rectangle(0, i*section_height, screen_width, (i+1)*section_height, 
                                   fill=colors[i], outline='')
        
        # Main container frame - larger for fullscreen
        container_width = min(900, screen_width - 100)
        container_height = min(650, screen_height - 100)
        
        main_frame = tk.Frame(self.window, bg='#1a1a2e', relief=tk.RAISED, borderwidth=3)
        main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, 
                        width=container_width, height=container_height)
        
        # Top decorative line
        tk.Frame(main_frame, bg='#00d9ff', height=6).pack(fill=tk.X)
        
        # Title section
        title_frame = tk.Frame(main_frame, bg='#1a1a2e')
        title_frame.pack(pady=30)
        
        tk.Label(title_frame, text="🎓", font=("Segoe UI Emoji", 70), 
                bg='#1a1a2e', fg='#00d9ff').pack()
        
        tk.Label(title_frame, text="LINEAR ALGEBRA APPLICATIONS", 
                font=("Segoe UI", 32, "bold"), bg='#1a1a2e', fg='#00d9ff').pack(pady=8)
        
        tk.Label(title_frame, text="Professional Interactive Solver & Learning Tool", 
                font=("Segoe UI", 14, "italic"), bg='#1a1a2e', fg='#a0a0a0').pack()
        
        # Decorative divider
        divider_frame = tk.Frame(main_frame, bg='#1a1a2e')
        divider_frame.pack(pady=20)
        tk.Frame(divider_frame, bg='#00d9ff', width=400, height=3).pack()
        
        # Team section
        team_frame = tk.Frame(main_frame, bg='#16213e', relief=tk.GROOVE, borderwidth=2)
        team_frame.pack(pady=15, padx=50, fill=tk.BOTH, expand=True)
        
        tk.Label(team_frame, text="👥 PROJECT TEAM", 
                font=("Segoe UI", 16, "bold"), bg='#16213e', fg='#00d9ff').pack(pady=15)
        
        # Team members
        members = [
            ("Muhammad Maauz Mansoor", "233599"),
            ("Muhammad Zain", "233597"),
            ("Zahid Zafar", "233579"),
            ("Ahmed Yasin", "233605")
        ]
        
        members_container = tk.Frame(team_frame, bg='#16213e')
        members_container.pack(pady=10)
        
        for i, (name, roll) in enumerate(members):
            member_frame = tk.Frame(members_container, bg='#2d4059', relief=tk.FLAT)
            member_frame.pack(pady=6, padx=30, fill=tk.X)
            
            row_frame = tk.Frame(member_frame, bg='#2d4059')
            row_frame.pack(pady=10, padx=20, fill=tk.X)
            
            # Bullet point
            tk.Label(row_frame, text="▪", font=("Arial", 18, "bold"), 
                    bg='#2d4059', fg='#00d9ff').pack(side=tk.LEFT, padx=(0, 15))
            
            # Name and roll number
            info_frame = tk.Frame(row_frame, bg='#2d4059')
            info_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            tk.Label(info_frame, text=name, font=("Segoe UI", 13, "bold"), 
                    bg='#2d4059', fg='white', anchor='w').pack(side=tk.LEFT)
            
            tk.Label(info_frame, text=f"  •  Roll# {roll}", font=("Segoe UI", 12), 
                    bg='#2d4059', fg='#95a5a6', anchor='w').pack(side=tk.LEFT)
        
        # Bottom section
        bottom_frame = tk.Frame(main_frame, bg='#1a1a2e')
        bottom_frame.pack(pady=20)
        
        # Start button
        self.start_btn = tk.Button(bottom_frame, text="🚀 START APPLICATION", 
                                   command=self.start_fade_out,
                                   font=("Segoe UI", 14, "bold"), 
                                   bg='#00d9ff', fg='#0f0c29',
                                   activebackground='#00b8d4', activeforeground='white',
                                   padx=50, pady=15, relief=tk.FLAT, 
                                   cursor='hand2', borderwidth=0)
        self.start_btn.pack(pady=8)
        
        # Footer
        self.footer_label = tk.Label(bottom_frame, 
                                     text="Application will start automatically in 5 seconds...", 
                                     font=("Segoe UI", 10, "italic"), 
                                     bg='#1a1a2e', fg='#7f8c8d')
        self.footer_label.pack(pady=8)
        
        # Copyright
        tk.Label(main_frame, text="© 2025 Linear Algebra Team - All Rights Reserved", 
                font=("Segoe UI", 9), bg='#1a1a2e', fg='#555').pack(side=tk.BOTTOM, pady=8)
        
        # Bottom decorative line
        tk.Frame(main_frame, bg='#00d9ff', height=6).pack(side=tk.BOTTOM, fill=tk.X)
        
        # Store main frame for fade effect
        self.main_frame = main_frame
        self.canvas = canvas
        
        # Initialize state variables
        self.app_started = False
        self.alpha = 1.0
        
        # Countdown timer
        self.countdown = 5
        self.update_countdown()
        
        # Auto-start timer (5 seconds)
        self.window.after(5000, self.start_fade_out)
        
        self.window.mainloop()
    
    def update_countdown(self):
        """Update countdown timer"""
        if self.countdown > 0 and not self.app_started:
            self.footer_label.config(
                text=f"Application will start automatically in {self.countdown} second{'s' if self.countdown != 1 else ''}..."
            )
            self.countdown -= 1
            self.window.after(1000, self.update_countdown)
    
    def start_fade_out(self):
        """Start fade out animation before closing"""
        if not self.app_started:
            self.app_started = True
            self.start_btn.config(state=tk.DISABLED)
            self.footer_label.config(text="Starting application...")
            self.fade_out()
    
    def fade_out(self):
        """Fade out effect"""
        if self.alpha > 0:
            self.alpha -= 0.05
            # Simulate fade by adjusting colors
            fade_color = self.calculate_fade_color('#1a1a2e', self.alpha)
            self.main_frame.config(bg=fade_color)
            
            # Continue fading
            self.window.after(30, self.fade_out)
        else:
            # Close window after fade
            self.window.destroy()
    
    def calculate_fade_color(self, color, alpha):
        """Calculate faded color"""
        # Convert hex to RGB
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        
        # Fade towards black
        r = int(r * alpha)
        g = int(g * alpha)
        b = int(b * alpha)
        
        # Convert back to hex
        return f'#{r:02x}{g:02x}{b:02x}'

class LinearAlgebraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Linear Algebra Applications - Professional Solver")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1a1a2e')
        
        # Modern header with gradient effect
        header_frame = tk.Frame(root, bg='#16213e', height=80)
        header_frame.pack(fill=tk.X)
        header = tk.Label(header_frame, text="🎓 Linear Algebra Applications", 
                         font=("Segoe UI", 28, "bold"), bg='#16213e', fg='#00d9ff', pady=25)
        header.pack()
        subtitle = tk.Label(header_frame, text="Professional Interactive Solver with Step-by-Step Explanations",
                           font=("Segoe UI", 11), bg='#16213e', fg='#a0a0a0', pady=0)
        subtitle.pack()
        
        # Create modern styled notebook
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TNotebook', background='#1a1a2e', borderwidth=0)
        style.configure('TNotebook.Tab', background='#2d4059', foreground='white', 
                       padding=[20, 10], font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', '#ea5455')],
                 foreground=[('selected', 'white')])
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Create modules
        self.create_linear_systems_tab()
        self.create_matrix_operations_tab()
        self.create_computer_graphics_tab()
        self.create_least_squares_tab()
        self.create_eigenvalues_tab()
        
    def create_linear_systems_tab(self):
        """Solve systems of linear equations"""
        frame = tk.Frame(self.notebook, bg='#f0f0f0')
        self.notebook.add(frame, text="📊 Linear Systems")
        
        # Modern header
        header_frame = tk.Frame(frame, bg='#3498db', height=60)
        header_frame.pack(fill=tk.X, pady=(0, 15))
        tk.Label(header_frame, text="Solve System of Linear Equations (Ax = b)", 
                font=("Segoe UI", 18, "bold"), bg='#3498db', fg='white').pack(pady=15)
        
        # Input frame
        input_frame = tk.Frame(frame, bg='#ecf0f1')
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Matrix A (comma-separated rows):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=0, sticky='w', padx=5)
        tk.Label(input_frame, text="Format: 1,2,3 (each row on new line)",
                bg='#ecf0f1', font=("Arial", 9, "italic"), fg='#666').grid(row=1, column=0, sticky='w', padx=5)
        self.linear_matrix_a = scrolledtext.ScrolledText(input_frame, width=40, height=5)
        self.linear_matrix_a.grid(row=2, column=0, padx=5, pady=5)
        self.linear_matrix_a.insert('1.0', "2, 1, -1\n-3, -1, 2\n-2, 1, 2")
        
        tk.Label(input_frame, text="Vector b (each value on new line):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=1, sticky='w', padx=5)
        tk.Label(input_frame, text="Format: One number per line",
                bg='#ecf0f1', font=("Arial", 9, "italic"), fg='#666').grid(row=1, column=1, sticky='w', padx=5)
        self.linear_vector_b = scrolledtext.ScrolledText(input_frame, width=20, height=5)
        self.linear_vector_b.grid(row=2, column=1, padx=5, pady=5)
        self.linear_vector_b.insert('1.0', "8\n-11\n-3")
        
        # Button frame for control buttons
        control_btn_frame = tk.Frame(frame, bg='#f0f0f0')
        control_btn_frame.pack(pady=10)
        
        tk.Button(control_btn_frame, text="📝 Load Example", command=self.load_linear_example,
                 bg='#95a5a6', fg='white', font=("Segoe UI", 10, "bold"), 
                 padx=15, pady=8, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_btn_frame, text="🗑️ Clear All", command=self.clear_linear_inputs,
                 bg='#e74c3c', fg='white', font=("Segoe UI", 10, "bold"), 
                 padx=15, pady=8, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Modern solve button with hover effect
        solve_btn = tk.Button(control_btn_frame, text="🔍 Solve System", command=self.solve_linear_system,
                 bg='#27ae60', fg='white', font=("Segoe UI", 13, "bold"), 
                 padx=30, pady=12, relief=tk.FLAT, cursor='hand2',
                 activebackground='#229954', activeforeground='white')
        solve_btn.pack(pady=15)
        
        # Modern results area with better styling
        result_frame = tk.Frame(frame, bg='#f0f0f0')
        result_frame.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)
        tk.Label(result_frame, text="📋 Solution & Step-by-Step Explanation:",
                font=("Segoe UI", 11, "bold"), bg='#f0f0f0').pack(anchor='w', pady=(0,5))
        self.linear_result = scrolledtext.ScrolledText(result_frame, width=130, height=22, 
                                                       font=("Consolas", 10),
                                                       bg='#ffffff', fg='#2c3e50',
                                                       relief=tk.SOLID, borderwidth=1)
        self.linear_result.pack(fill=tk.BOTH, expand=True)
        
    def create_matrix_operations_tab(self):
        """Matrix operations: multiplication, inverse, determinant, eigenvalues"""
        frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(frame, text="🔢 Matrix Operations")
        
        tk.Label(frame, text="Matrix Operations", font=("Arial", 16, "bold"), 
                bg='#ecf0f1').pack(pady=10)
        
        # Input frame
        input_frame = tk.Frame(frame, bg='#ecf0f1')
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Matrix A:", bg='#ecf0f1', 
                font=("Arial", 11)).grid(row=0, column=0, padx=5)
        tk.Label(input_frame, text="Format: comma-separated values",
                bg='#ecf0f1', font=("Arial", 9, "italic"), fg='#666').grid(row=1, column=0, sticky='w', padx=5)
        self.matrix_a = scrolledtext.ScrolledText(input_frame, width=35, height=6)
        self.matrix_a.grid(row=2, column=0, padx=5, pady=5)
        self.matrix_a.insert('1.0', "4, 7\n2, 6")
        
        tk.Label(input_frame, text="Matrix B (for operations):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=1, padx=5)
        tk.Label(input_frame, text="Format: comma-separated values",
                bg='#ecf0f1', font=("Arial", 9, "italic"), fg='#666').grid(row=1, column=1, sticky='w', padx=5)
        self.matrix_b = scrolledtext.ScrolledText(input_frame, width=35, height=6)
        self.matrix_b.grid(row=2, column=1, padx=5, pady=5)
        self.matrix_b.insert('1.0', "3, 1\n2, 5")
        
        # Control buttons
        control_frame = tk.Frame(frame, bg='#ecf0f1')
        control_frame.pack(pady=5)
        
        tk.Button(control_frame, text="📝 Load Example", command=self.load_matrix_example,
                 bg='#95a5a6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🗑️ Clear All", command=self.clear_matrix_inputs,
                 bg='#e74c3c', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="💾 Save Results", command=lambda: self.save_results(self.matrix_result),
                 bg='#3498db', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="📋 Copy", command=lambda: self.copy_to_clipboard(self.matrix_result),
                 bg='#9b59b6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Operation buttons
        btn_frame = tk.Frame(frame, bg='#ecf0f1')
        btn_frame.pack(pady=10)
        
        operations = [
            ("➕ Add A+B", self.matrix_add),
            ("➖ Subtract A-B", self.matrix_subtract),
            ("✖️ Multiply A×B", self.matrix_multiply),
            ("🔄 Inverse A⁻¹", self.matrix_inverse),
            ("📐 Det(A)", self.matrix_determinant),
            ("🔀 Transpose Aᵀ", self.matrix_transpose),
            ("📊 Rank(A)", self.matrix_rank),
            ("🔢 Trace(A)", self.matrix_trace),
            ("⚡ Eigenvalues", self.matrix_eigenvalues)
        ]
        
        for i, (text, cmd) in enumerate(operations):
            tk.Button(btn_frame, text=text, command=cmd, bg='#3498db', fg='white',
                     font=("Arial", 10, "bold"), width=15, pady=5).grid(
                         row=i//3, column=i%3, padx=5, pady=5)
        
        # Results
        self.matrix_result = scrolledtext.ScrolledText(frame, width=120, height=18,
                                                       font=("Courier", 10))
        self.matrix_result.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
    def create_computer_graphics_tab(self):
        """2D transformations for computer graphics"""
        frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(frame, text="🎨 Computer Graphics")
        
        tk.Label(frame, text="2D Transformations (Linear Algebra in Graphics)", 
                font=("Arial", 16, "bold"), bg='#ecf0f1').pack(pady=10)
        
        # Control frame
        control_frame = tk.Frame(frame, bg='#ecf0f1')
        control_frame.pack(pady=10)
        
        tk.Label(control_frame, text="Rotation Angle (degrees):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.rotation_angle = tk.Entry(control_frame, width=10, font=("Arial", 11))
        self.rotation_angle.grid(row=0, column=1, padx=5)
        self.rotation_angle.insert(0, "45")
        
        tk.Label(control_frame, text="Scale Factor:", bg='#ecf0f1', 
                font=("Arial", 11)).grid(row=0, column=2, padx=5)
        self.scale_factor = tk.Entry(control_frame, width=10, font=("Arial", 11))
        self.scale_factor.grid(row=0, column=3, padx=5)
        self.scale_factor.insert(0, "1.5")
        
        tk.Label(control_frame, text="Shear Factor:", bg='#ecf0f1', 
                font=("Arial", 11)).grid(row=0, column=4, padx=5)
        self.shear_factor = tk.Entry(control_frame, width=10, font=("Arial", 11))
        self.shear_factor.grid(row=0, column=5, padx=5)
        self.shear_factor.insert(0, "0.5")
        
        tk.Label(control_frame, text="Translation X:", bg='#ecf0f1', 
                font=("Arial", 11)).grid(row=1, column=0, padx=5)
        self.translate_x = tk.Entry(control_frame, width=10, font=("Arial", 11))
        self.translate_x.grid(row=1, column=1, padx=5)
        self.translate_x.insert(0, "2")
        
        tk.Label(control_frame, text="Translation Y:", bg='#ecf0f1', 
                font=("Arial", 11)).grid(row=1, column=2, padx=5)
        self.translate_y = tk.Entry(control_frame, width=10, font=("Arial", 11))
        self.translate_y.grid(row=1, column=3, padx=5)
        self.translate_y.insert(0, "1")
        
        # Control buttons
        control_btn_frame = tk.Frame(frame, bg='#ecf0f1')
        control_btn_frame.pack(pady=5)
        
        tk.Button(control_btn_frame, text="📝 Load Example", command=self.load_graphics_example,
                 bg='#95a5a6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_btn_frame, text="🗑️ Clear", command=self.clear_graphics_inputs,
                 bg='#e74c3c', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Buttons
        btn_frame = tk.Frame(frame, bg='#ecf0f1')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="🔄 Rotation", command=self.apply_rotation,
                 bg='#e74c3c', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="📏 Scaling", command=self.apply_scaling,
                 bg='#9b59b6', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="↗️ Shearing", command=self.apply_shearing,
                 bg='#f39c12', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="➡️ Translation", command=self.apply_translation,
                 bg='#1abc9c', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="🪞 Reflection X", command=self.apply_reflection_x,
                 bg='#34495e', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=1, column=0, padx=5)
        tk.Button(btn_frame, text="🪞 Reflection Y", command=self.apply_reflection_y,
                 bg='#2c3e50', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=1, column=1, padx=5)
        tk.Button(btn_frame, text="🔁 Combined", command=self.apply_combined_transforms,
                 bg='#16a085', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=1, column=2, padx=5)
        tk.Button(btn_frame, text="🔄 Reset View", command=self.reset_graphics,
                 bg='#95a5a6', fg='white', font=("Arial", 10, "bold"), 
                 width=13, pady=5).grid(row=1, column=3, padx=5)
        
        # Canvas for plotting
        self.graphics_canvas_frame = tk.Frame(frame, bg='white')
        self.graphics_canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
    def create_least_squares_tab(self):
        """Least squares approximation and curve fitting"""
        frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(frame, text="📈 Least Squares")
        
        tk.Label(frame, text="Least Squares Curve Fitting", 
                font=("Arial", 16, "bold"), bg='#ecf0f1').pack(pady=10)
        
        # Input frame
        input_frame = tk.Frame(frame, bg='#ecf0f1')
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="X values (comma-separated):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.ls_x = tk.Entry(input_frame, width=40, font=("Arial", 11))
        self.ls_x.grid(row=1, column=0, padx=5, pady=5)
        self.ls_x.insert(0, "0, 1, 2, 3, 4, 5")
        
        tk.Label(input_frame, text="Y values (comma-separated):", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=0, column=1, padx=5)
        self.ls_y = tk.Entry(input_frame, width=40, font=("Arial", 11))
        self.ls_y.grid(row=1, column=1, padx=5, pady=5)
        self.ls_y.insert(0, "1, 2.5, 3.8, 5.5, 7.2, 8.9")
        
        tk.Label(input_frame, text="Polynomial Degree:", 
                bg='#ecf0f1', font=("Arial", 11)).grid(row=2, column=0, padx=5)
        self.poly_degree = tk.Entry(input_frame, width=10, font=("Arial", 11))
        self.poly_degree.grid(row=3, column=0, padx=5, pady=5)
        self.poly_degree.insert(0, "1")
        
        # Control buttons
        control_frame = tk.Frame(frame, bg='#ecf0f1')
        control_frame.pack(pady=5)
        
        tk.Button(control_frame, text="📝 Load Example", command=self.load_ls_example,
                 bg='#95a5a6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🗑️ Clear", command=self.clear_ls_inputs,
                 bg='#e74c3c', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="💾 Save", command=lambda: self.save_results(self.ls_result),
                 bg='#3498db', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        # Buttons
        btn_frame = tk.Frame(frame, bg='#ecf0f1')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="📊 Linear Fit", command=self.fit_linear,
                 bg='#27ae60', fg='white', font=("Arial", 11, "bold"), 
                 width=15, pady=5).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="📈 Polynomial Fit", command=self.fit_polynomial,
                 bg='#2980b9', fg='white', font=("Arial", 11, "bold"), 
                 width=15, pady=5).grid(row=0, column=1, padx=5)
        
        # Results and plot
        result_frame = tk.Frame(frame, bg='#ecf0f1')
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.ls_result = scrolledtext.ScrolledText(result_frame, width=60, height=10,
                                                   font=("Courier", 10))
        self.ls_result.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.ls_canvas_frame = tk.Frame(result_frame, bg='white')
        self.ls_canvas_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
    def create_eigenvalues_tab(self):
        """Eigenvalue and eigenvector calculations"""
        frame = tk.Frame(self.notebook, bg='#ecf0f1')
        self.notebook.add(frame, text="⚡ Eigenvalues")
        
        # Control buttons frame
        control_frame = tk.Frame(frame, bg='#ecf0f1')
        control_frame.pack(pady=5)
        
        tk.Button(control_frame, text="📝 Load Example", command=self.load_eigen_example,
                 bg='#95a5a6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🗑️ Clear", command=self.clear_eigen_inputs,
                 bg='#e74c3c', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="💾 Save", command=lambda: self.save_results(self.eigen_result),
                 bg='#3498db', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="📋 Copy", command=lambda: self.copy_to_clipboard(self.eigen_result),
                 bg='#9b59b6', fg='white', font=("Arial", 9, "bold"), 
                 padx=12, pady=5, relief=tk.FLAT, cursor='hand2').pack(side=tk.LEFT, padx=5)
        
        tk.Label(frame, text="Eigenvalues and Eigenvectors", 
                font=("Arial", 16, "bold"), bg='#ecf0f1').pack(pady=10)
        
        # Input
        tk.Label(frame, text="Enter Matrix (comma-separated rows):", 
                bg='#ecf0f1', font=("Arial", 11)).pack()
        self.eigen_matrix = scrolledtext.ScrolledText(frame, width=50, height=6,
                                                      font=("Arial", 11))
        self.eigen_matrix.pack(pady=10)
        self.eigen_matrix.insert('1.0', "3, 1\n1, 3")
        
        tk.Button(frame, text="⚡ Calculate Eigenvalues & Eigenvectors", 
                 command=self.calculate_eigenvalues, bg='#e74c3c', fg='white',
                 font=("Arial", 12, "bold"), padx=20, pady=10).pack(pady=10)
        
        # Results
        self.eigen_result = scrolledtext.ScrolledText(frame, width=120, height=25,
                                                      font=("Courier", 10))
        self.eigen_result.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
    # ==================== Linear Systems ====================
    def solve_linear_system(self):
        try:
            # Parse input
            A_text = self.linear_matrix_a.get('1.0', tk.END).strip()
            b_text = self.linear_vector_b.get('1.0', tk.END).strip()
            
            A = np.array([[float(x) for x in row.split(',')] 
                         for row in A_text.split('\n') if row.strip()])
            
            # Parse b - handle both comma-separated and newline-separated
            if ',' in b_text:
                b = np.array([float(x.strip()) for x in b_text.split(',') if x.strip()])
            else:
                b = np.array([float(x.strip()) for x in b_text.split('\n') if x.strip()])
            
            # Solve
            x = np.linalg.solve(A, b)
            
            # Display results with professional explanation
            result = "\n" + "═"*90 + "\n"
            result += "│" + " "*18 + "LINEAR SYSTEM SOLUTION" + " "*18 + "│\n"
            result += "│" + " "*15 + "Complete Professional Explanation" + " "*15 + "│\n"
            result += "═"*90 + "\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  📚 CONCEPT: What is a System of Linear Equations?                      ║\n"
            result += "║                                                                          ║\n"
            result += "║  A system of linear equations is a collection of equations that share   ║\n"
            result += "║  the same variables. We need to find values that satisfy ALL equations. ║\n"
            result += "║                                                                          ║\n"
            result += "║  Example: Finding intersection of lines/planes                          ║\n"
            result += "║                                                                          ║\n"
            result += "║  We write it as: Ax = b                                                 ║\n"
            result += "║    where: A = coefficient matrix (known numbers)                        ║\n"
            result += "║           x = variable vector (what we're finding)                      ║\n"
            result += "║           b = constant vector (right side values)                       ║\n"
            result += "║                                                                          ║\n"
            result += "║  📌 Real-World Applications:                                            ║\n"
            result += "║    • Circuit Analysis (Kirchhoff's laws)                                ║\n"
            result += "║    • Economics (supply-demand equilibrium)                              ║\n"
            result += "║    • Engineering (stress-strain problems)                               ║\n"
            result += "║    • Chemistry (balancing equations)                                    ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "━"*90 + "\n"
            result += "GIVEN PROBLEM:\n"
            result += "━"*90 + "\n\n"
            result += f"Matrix A (coefficients):\n{A}\n\n"
            result += f"Vector b (constants):\n{b}\n\n"
            result += f"Find: Vector x such that Ax = b\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  🔍 METHOD: Gaussian Elimination (Row Reduction)                        ║\n"
            result += "║                                                                          ║\n"
            result += "║  WHY use Gaussian Elimination?                                          ║\n"
            result += "║    ✓ Systematic & reliable algorithm                                    ║\n"
            result += "║    ✓ Works for any size system                                          ║\n"
            result += "║    ✓ Computers use this method (very efficient!)                        ║\n"
            result += "║    ✓ Reveals if system has unique/no/infinite solutions                ║\n"
            result += "║                                                                          ║\n"
            result += "║  HOW it works (3 stages):                                               ║\n"
            result += "║    Stage 1: Form augmented matrix [A|b]                                 ║\n"
            result += "║    Stage 2: Forward elimination (create zeros below diagonal)           ║\n"
            result += "║    Stage 3: Back substitution (solve from bottom to top)                ║\n"
            result += "║                                                                          ║\n"
            result += "║  Allowed operations (don't change solution):                            ║\n"
            result += "║    • Swap two rows                                                      ║\n"
            result += "║    • Multiply a row by non-zero constant                                ║\n"
            result += "║    • Add/subtract multiple of one row to another                        ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "="*90 + "\n"
            result += "STAGE 1: Form Augmented Matrix [A|b]\n"
            result += "="*90 + "\n\n"
            result += "Concept: Combine A and b into one matrix for easy manipulation\n\n"
            
            # Augmented matrix
            aug = np.column_stack([A, b])
            result += f"Augmented matrix [A|b]:\n{aug}\n\n"
            result += "Each row represents one equation\n"
            result += "Last column is the right-hand side (b values)\n\n"
            
            result += "="*90 + "\n"
            result += "STAGE 2: Forward Elimination (Creating Upper Triangular Matrix)\n"
            result += "="*90 + "\n\n"
            result += "Goal: Create zeros below the diagonal (lower-left triangle)\n"
            result += "We work column by column, from left to right\n\n"
            
            # Perform Gaussian elimination with detailed steps
            n_rows = len(b)
            aug_work = aug.copy()
            
            for col in range(n_rows):
                result += f"\n{'─'*90}\n"
                result += f"COLUMN {col+1}: Making zeros below position ({col+1},{col+1})\n"
                result += f"{'─'*90}\n\n"
                
                # Find pivot
                pivot_row = col + np.argmax(np.abs(aug_work[col:, col]))
                if pivot_row != col:
                    result += f"⚠ Pivoting Strategy: Swap rows for numerical stability\n"
                    result += f"  Row {col+1} ↔ Row {pivot_row+1}\n"
                    result += f"  Reason: Larger pivot (|{aug_work[pivot_row, col]:.6f}| > |{aug_work[col, col]:.6f}|) reduces rounding errors\n\n"
                    aug_work[[col, pivot_row]] = aug_work[[pivot_row, col]]
                    result += f"After swap:\n{aug_work}\n\n"
                
                pivot = aug_work[col, col]
                result += f"Pivot element: a[{col+1},{col+1}] = {pivot:.6f}\n\n"
                
                # Eliminate below pivot
                for row in range(col + 1, n_rows):
                    if abs(aug_work[row, col]) > 1e-10:
                        multiplier = aug_work[row, col] / pivot
                        result += f"Step: Eliminate position ({row+1},{col+1})\n"
                        result += f"  Current value: {aug_work[row, col]:.6f}\n"
                        result += f"  Multiplier = a[{row+1},{col+1}] / a[{col+1},{col+1}] = {aug_work[row, col]:.6f} / {pivot:.6f} = {multiplier:.6f}\n"
                        result += f"  Operation: R{row+1} = R{row+1} - ({multiplier:.6f}) × R{col+1}\n\n"
                        
                        # Show detailed calculation for each element
                        result += f"  Element-by-element calculation:\n"
                        old_row = aug_work[row].copy()
                        for j in range(len(aug_work[row])):
                            if j < len(aug_work[row]) - 1:
                                result += f"    New a[{row+1},{j+1}] = {old_row[j]:.6f} - ({multiplier:.6f})×{aug_work[col,j]:.6f} = {old_row[j] - multiplier*aug_work[col,j]:.6f}\n"
                            else:
                                result += f"    New b[{row+1}] = {old_row[j]:.6f} - ({multiplier:.6f})×{aug_work[col,j]:.6f} = {old_row[j] - multiplier*aug_work[col,j]:.6f}\n"
                        
                        aug_work[row] = old_row - multiplier * aug_work[col]
                        result += f"\n  Result:\n{aug_work}\n\n"
            
            result += "="*90 + "\n"
            result += "✓ Forward Elimination Complete!\n"
            result += "="*90 + "\n\n"
            result += "Final Upper Triangular Matrix:\n"
            result += f"{aug_work}\n\n"
            result += "Notice: All elements below the diagonal are now zero (or very close to zero)\n\n"
            
            result += "="*90 + "\n"
            result += "STAGE 3: Back Substitution (Finding the Solution)\n"
            result += "="*90 + "\n\n"
            result += "Now solve from bottom equation to top equation\n"
            result += "The system is now easy to solve because it's triangular!\n\n"
            
            # Back substitution with detailed steps
            x_solution = np.zeros(n_rows)
            for i in range(n_rows-1, -1, -1):
                result += f"{'─'*90}\n"
                result += f"Solving for x{i+1} (from row {i+1}):\n"
                result += f"{'─'*90}\n\n"
                
                # Show the equation
                eq_parts = []
                for j in range(n_rows):
                    if abs(aug_work[i, j]) > 1e-10:
                        if j <= i:
                            eq_parts.append(f"{aug_work[i,j]:.4f}·x{j+1}")
                        else:
                            eq_parts.append(f"{aug_work[i,j]:.4f}·({x_solution[j]:.6f})")
                
                result += f"Equation {i+1}: {' + '.join(eq_parts)} = {aug_work[i,-1]:.6f}\n\n"
                
                # Calculate sum of known terms
                sum_known = sum(aug_work[i, j] * x_solution[j] for j in range(i+1, n_rows))
                
                if i < n_rows-1:
                    result += f"Known terms (already solved):\n"
                    for j in range(i+1, n_rows):
                        if abs(aug_work[i, j]) > 1e-10:
                            result += f"  {aug_work[i,j]:.6f} × x{j+1} = {aug_work[i,j]:.6f} × {x_solution[j]:.6f} = {aug_work[i,j]*x_solution[j]:.6f}\n"
                    result += f"  Sum of known terms = {sum_known:.6f}\n\n"
                
                result += f"Solving:\n"
                result += f"  {aug_work[i,i]:.6f}·x{i+1} = {aug_work[i,-1]:.6f}"
                if abs(sum_known) > 1e-10:
                    result += f" - ({sum_known:.6f})"
                result += f"\n  {aug_work[i,i]:.6f}·x{i+1} = {aug_work[i,-1] - sum_known:.6f}\n"
                
                x_solution[i] = (aug_work[i, -1] - sum_known) / aug_work[i, i]
                result += f"  x{i+1} = {aug_work[i,-1] - sum_known:.6f} / {aug_work[i,i]:.6f}\n"
                result += f"  x{i+1} = {x_solution[i]:.6f}\n\n"
            
            result += "="*90 + "\n"
            result += "✓ Back Substitution Complete!\n"
            result += "="*90 + "\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  🎯 FINAL SOLUTION                                                       ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "Solution Vector x:\n"
            for i, val in enumerate(x_solution):
                result += f"  x{i+1} = {val:.6f}\n"
            
            result += f"\nAs NumPy array:\n{x}\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  ✓ VERIFICATION: Does this solution satisfy Ax = b?                     ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "Let's check by computing A × x:\n\n"
            Ax = A @ x
            result += f"A × x = \n{A}\n   ×\n{x.reshape(-1,1)}\n   =\n{Ax.reshape(-1,1)}\n\n"
            
            result += f"Expected (b) = {b}\n"
            result += f"Computed (Ax) = {Ax}\n\n"
            
            error = np.linalg.norm(Ax - b)
            result += f"Error = ||Ax - b|| = {error:.2e}\n\n"
            
            if error < 1e-10:
                result += "✓ Perfect! Error is essentially zero (within machine precision)\n"
                result += "✓ The solution is correct!\n\n"
            else:
                result += f"⚠ Small numerical error due to floating-point arithmetic\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  📖 SUMMARY                                                              ║\n"
            result += "║                                                                          ║\n"
            result += f"║  • System size: {n_rows}×{n_rows} matrix with {n_rows} unknowns                                      ║\n"
            result += "║  • Method used: Gaussian Elimination + Back Substitution                ║\n"
            result += "║  • Solution type: Unique solution (system is non-singular)              ║\n"
            result += f"║  • Accuracy: Error = {error:.2e}                                           ║\n"
            result += "║                                                                          ║\n"
            result += "║  This method always works when:                                         ║\n"
            result += "║    ✓ Matrix A is square (same # equations and unknowns)                 ║\n"
            result += "║    ✓ Matrix A is non-singular (determinant ≠ 0)                         ║\n"
            result += "║    ✓ All equations are independent (not redundant)                      ║\n"
            result += "╚" + "═"*88 + "╝\n"
            
            self.linear_result.config(state=tk.NORMAL)
            self.linear_result.delete('1.0', tk.END)
            self.linear_result.insert('1.0', result)
            self.linear_result.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error solving system:\n{str(e)}")
            
    # ==================== Matrix Operations ====================
    def parse_matrix(self, text_widget):
        text = text_widget.get('1.0', tk.END).strip()
        return np.array([[float(x) for x in row.split(',')] 
                        for row in text.split('\n') if row.strip()])
    
    def matrix_add(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            B = self.parse_matrix(self.matrix_b)
            result = A + B
            
            output = "MATRIX ADDITION\n" + "=" * 80 + "\n"
            output += f"Matrix A:\n{A}\n\n"
            output += f"Matrix B:\n{B}\n\n"
            output += f"A + B =\n{result}\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def matrix_multiply(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            B = self.parse_matrix(self.matrix_b)
            result = A @ B
            
            output = "MATRIX MULTIPLICATION (BEGINNER'S GUIDE)\n" + "=" * 80 + "\n\n"
            output += f"Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            output += f"Matrix B ({B.shape[0]}×{B.shape[1]}):\n{B}\n\n"
            
            output += "╔═══════════════════════════════════════════════════════════════════╗\n"
            output += "║  CONCEPT: Matrix multiplication kaise karte hain?                ║\n"
            output += "║  Rule: Row of A × Column of B = One element in result           ║\n"
            output += "║  Formula: C[i,j] = Σ(A[i,k] × B[k,j]) for all k                ║\n"
            output += "╚═══════════════════════════════════════════════════════════════════╝\n\n"
            
            # Check dimensions
            output += f"STEP 0: Check if multiplication is possible\n"
            output += f"  → A ka size: {A.shape[0]}×{A.shape[1]} (rows × columns)\n"
            output += f"  → B ka size: {B.shape[0]}×{B.shape[1]} (rows × columns)\n"
            output += f"  → A ki columns ({A.shape[1]}) = B ki rows ({B.shape[0]})? "
            if A.shape[1] == B.shape[0]:
                output += "✓ YES! Multiplication possible hai\n"
                output += f"  → Result ka size hoga: {A.shape[0]}×{B.shape[1]}\n\n"
            else:
                output += "✗ NO! Multiplication not possible\n\n"
                self.matrix_result.delete('1.0', tk.END)
                self.matrix_result.insert('1.0', output)
                return
            
            output += "="*80 + "\n"
            output += "DETAILED STEP-BY-STEP CALCULATION:\n"
            output += "="*80 + "\n\n"
            
            m, n, p = A.shape[0], B.shape[1], A.shape[1]
            for i in range(m):
                for j in range(n):
                    output += f"┌─ Calculating Element at Position ({i+1},{j+1}) ─┐\n"
                    output += f"│\n"
                    output += f"│  CONCEPT: Row {i+1} of A × Column {j+1} of B\n"
                    output += f"│\n"
                    output += f"│  Row {i+1} of A = {A[i,:]}\n"
                    output += f"│  Column {j+1} of B = {B[:,j]}\n"
                    output += f"│\n"
                    output += f"│  FORMULA: Multiply corresponding elements, then add\n"
                    output += f"│\n"
                    
                    # Individual multiplications
                    for k in range(p):
                        product = A[i,k] * B[k,j]
                        output += f"│  Step {k+1}: ({A[i,k]:.2f}) × ({B[k,j]:.2f}) = {product:.4f}\n"
                    
                    output += f"│\n"
                    output += f"│  Now ADD all these products:\n"
                    terms_str = " + ".join([f"{A[i,k]*B[k,j]:.4f}" for k in range(p)])
                    output += f"│  {terms_str}\n"
                    output += f"│\n"
                    output += f"│  FINAL ANSWER: Element({i+1},{j+1}) = {result[i,j]:.4f}\n"
                    output += f"└" + "─"*50 + "┘\n\n"
            
            output += "\n" + "="*80 + "\n"
            output += "FINAL RESULT MATRIX (A × B):\n"
            output += "="*80 + "\n"
            output += f"\n{result}\n\n"
            output += "✓ Matrix multiplication complete!\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def matrix_inverse(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            det = np.linalg.det(A)
            
            output = "MATRIX INVERSE (COMPLETE BEGINNER'S GUIDE)\n" + "=" * 80 + "\n\n"
            output += f"Matrix A:\n{A}\n\n"
            
            output += "╔═══════════════════════════════════════════════════════════════════╗\n"
            output += "║  WHAT IS MATRIX INVERSE (A⁻¹)?                                   ║\n"
            output += "║  • Inverse ek aisi matrix hai jisse multiply karke Identity      ║\n"
            output += "║    matrix milti hai: A × A⁻¹ = I                                 ║\n"
            output += "║  • Jaise numbers main: 5 × (1/5) = 1                             ║\n"
            output += "║  • Matrices main: A × A⁻¹ = Identity Matrix                      ║\n"
            output += "╚═══════════════════════════════════════════════════════════════════╝\n\n"
            
            output += "─"*80 + "\n"
            output += "STEP 1: Pehle check karo - Kya inverse possible hai?\n"
            output += "─"*80 + "\n"
            output += "\nRule: Inverse sirf tab exist karta hai jab determinant ≠ 0\n"
            output += "\nCalculating determinant...\n"
            output += f"det(A) = {det:.6f}\n\n"
            
            if abs(det) < 1e-10:
                output += "❌ PROBLEM: Determinant = 0 (or very close to 0)\n\n"
                output += "Matrix is SINGULAR - Inverse NAHI nikal sakta!\n\n"
                output += "Why? Kyunki:\n"
                output += "  • det(A) = 0 means matrix 'collapsed' hai\n"
                output += "  • Rows/columns linearly dependent hain\n"
                output += "  • Information lost hai, wapas nahi aa sakti\n\n"
                output += "Solution: Matrix ko change karo taaki det ≠ 0 ho\n"
            else:
                output += "✓ Good! det(A) ≠ 0, so inverse EXIST karta hai\n\n"
                
                output += "─"*80 + "\n"
                output += "STEP 2: Inverse calculate karne ka formula\n"
                output += "─"*80 + "\n\n"
                
                if A.shape[0] == 2:
                    output += "For 2×2 matrix:\n\n"
                    output += "     ┌          ┐⁻¹       1      ┌           ┐\n"
                    output += "     │  a    b  │    = ─────  ×  │   d   -b  │\n"
                    output += "     │          │      det(A)    │           │\n"
                    output += "     │  c    d  │                │  -c    a  │\n"
                    output += "     └          ┘                └           ┘\n\n"
                    output += "Steps:\n"
                    output += "  1. Swap diagonal elements (a ↔ d)\n"
                    output += "  2. Change signs of off-diagonal (-b, -c)\n"
                    output += "  3. Multiply by 1/det\n\n"
                    output += f"For our matrix A = [[{A[0,0]}, {A[0,1]}], [{A[1,0]}, {A[1,1]}]]:\n\n"
                    output += f"  a = {A[0,0]}, b = {A[0,1]}, c = {A[1,0]}, d = {A[1,1]}\n"
                    output += f"  det = {det:.6f}\n\n"
                    output += f"  After swapping & changing signs: [[{A[1,1]}, {-A[0,1]}], [{-A[1,0]}, {A[0,0]}]]\n\n"
                
                output += "─"*80 + "\n"
                output += "STEP 3: Calculate karo (using numerical method)\n"
                output += "─"*80 + "\n\n"
                
                inv = np.linalg.inv(A)
                output += f"Computed Inverse Matrix:\n\n"
                output += "A⁻¹ =\n"
                output += f"{inv}\n\n"
                
                output += "─"*80 + "\n"
                output += "STEP 4: VERIFICATION - Kya sach main inverse hai?\n"
                output += "─"*80 + "\n\n"
                output += "Test: A × A⁻¹ should give Identity Matrix\n\n"
                output += "Identity Matrix kya hai?\n"
                output += "  • Diagonal pe 1, baaki jagah 0\n"
                if A.shape[0] == 2:
                    output += "  • Example: [[1, 0], [0, 1]]\n\n"
                elif A.shape[0] == 3:
                    output += "  • Example: [[1, 0, 0], [0, 1, 0], [0, 0, 1]]\n\n"
                
                output += "Calculating A × A⁻¹...\n\n"
                verify = A @ inv
                output += f"A × A⁻¹ =\n{verify}\n\n"
                
                # Check if close to identity
                identity = np.eye(A.shape[0])
                output += f"Expected (Identity Matrix):\n{identity}\n\n"
                
                identity_error = np.linalg.norm(verify - identity)
                output += f"Difference (error): {identity_error:.2e}\n\n"
                
                if identity_error < 1e-10:
                    output += "✓✓✓ PERFECT! Result is Identity Matrix!\n"
                    output += "Verification SUCCESSFUL - Inverse is CORRECT! ✓\n\n"
                else:
                    output += "⚠ Close enough (computer rounding error)\n\n"
                
                output += "═"*80 + "\n"
                output += "✓ INVERSE CALCULATION COMPLETE!\n"
                output += "═"*80 + "\n\n"
                output += "Summary:\n"
                output += f"  • Original Matrix: A\n"
                output += f"  • Inverse Matrix: A⁻¹\n"
                output += f"  • Verification: A × A⁻¹ = Identity ✓\n"
                output += f"  • Determinant: {det:.6f} (non-zero, so inverse exists)\n"
                
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def matrix_determinant(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            det = np.linalg.det(A)
            
            output = "DETERMINANT CALCULATION\n" + "=" * 80 + "\n"
            output += f"Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            
            if A.shape[0] == 2:
                output += "FORMULA for 2×2 matrix:\n"
                output += "det([[a, b], [c, d]]) = ad - bc\n\n"
                output += "STEP-BY-STEP CALCULATION:\n"
                output += f"Step 1: Identify elements\n"
                output += f"  a = {A[0,0]}, b = {A[0,1]}\n"
                output += f"  c = {A[1,0]}, d = {A[1,1]}\n\n"
                output += f"Step 2: Calculate ad\n"
                output += f"  ad = ({A[0,0]}) × ({A[1,1]}) = {A[0,0]*A[1,1]:.6f}\n\n"
                output += f"Step 3: Calculate bc\n"
                output += f"  bc = ({A[0,1]}) × ({A[1,0]}) = {A[0,1]*A[1,0]:.6f}\n\n"
                output += f"Step 4: Subtract\n"
                output += f"  det = ad - bc = {A[0,0]*A[1,1]:.6f} - {A[0,1]*A[1,0]:.6f}\n"
                output += f"  det = {det:.6f}\n\n"
            elif A.shape[0] == 3:
                output += "FORMULA for 3×3 matrix (Cofactor Expansion):\n"
                output += "det(A) = a₁₁×M₁₁ - a₁₂×M₁₂ + a₁₃×M₁₃\n\n"
                output += "CALCULATION:\n"
                # Calculate minors for first row
                m11 = A[1,1]*A[2,2] - A[1,2]*A[2,1]
                m12 = A[1,0]*A[2,2] - A[1,2]*A[2,0]
                m13 = A[1,0]*A[2,1] - A[1,1]*A[2,0]
                output += f"Minor M₁₁ = ({A[1,1]})×({A[2,2]}) - ({A[1,2]})×({A[2,1]}) = {m11:.6f}\n"
                output += f"Minor M₁₂ = ({A[1,0]})×({A[2,2]}) - ({A[1,2]})×({A[2,0]}) = {m12:.6f}\n"
                output += f"Minor M₁₃ = ({A[1,0]})×({A[2,1]}) - ({A[1,1]})×({A[2,0]}) = {m13:.6f}\n\n"
                output += f"det(A) = ({A[0,0]})×({m11:.4f}) - ({A[0,1]})×({m12:.4f}) + ({A[0,2]})×({m13:.4f})\n"
                output += f"det(A) = {A[0,0]*m11:.6f} - {A[0,1]*m12:.6f} + {A[0,2]*m13:.6f}\n"
                output += f"det(A) = {det:.6f}\n\n"
            else:
                output += f"det(A) = {det:.6f}\n\n"
                output += "(For matrices larger than 3×3, numerical methods are used)\n\n"
            
            output += "=" * 80 + "\n"
            output += f"FINAL ANSWER: det(A) = {det:.6f}\n\n"
            
            # Interpretation
            if abs(det) < 1e-10:
                output += "INTERPRETATION: Matrix is SINGULAR (det ≈ 0)\n"
                output += "→ Matrix is not invertible\n"
                output += "→ Columns/rows are linearly dependent\n"
            else:
                output += "INTERPRETATION: Matrix is NON-SINGULAR (det ≠ 0)\n"
                output += "→ Matrix is invertible\n"
                output += "→ Columns/rows are linearly independent\n"
                
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def matrix_eigenvalues(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            eigenvalues, eigenvectors = np.linalg.eig(A)
            
            output = "EIGENVALUES\n" + "=" * 80 + "\n"
            output += f"Matrix A:\n{A}\n\n"
            output += f"Eigenvalues:\n{eigenvalues}\n\n"
            output += "Eigenvalues (detailed):\n"
            for i, val in enumerate(eigenvalues):
                output += f"λ{i+1} = {val:.6f}\n"
                
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def matrix_rank(self):
        try:
            A = self.parse_matrix(self.matrix_a)
            rank = np.linalg.matrix_rank(A)
            
            output = "MATRIX RANK\n" + "=" * 80 + "\n"
            output += f"Matrix A ({A.shape[0]}x{A.shape[1]}):\n{A}\n\n"
            output += f"Rank(A) = {rank}\n\n"
            
            if rank == min(A.shape):
                output += "Matrix has FULL RANK\n"
            else:
                output += f"Matrix is RANK DEFICIENT (nullity = {min(A.shape) - rank})\n"
                
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', output)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    # ==================== Computer Graphics ====================
    def plot_transformation(self, original, transformed, title, transformation_matrix):
        for widget in self.graphics_canvas_frame.winfo_children():
            widget.destroy()
            
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)
        
        # Plot original shape
        ax.fill(original[0], original[1], alpha=0.5, color='blue', label='Original')
        ax.plot(original[0], original[1], 'b-', linewidth=2)
        
        # Plot transformed shape
        ax.fill(transformed[0], transformed[1], alpha=0.5, color='red', label='Transformed')
        ax.plot(transformed[0], transformed[1], 'r-', linewidth=2)
        
        ax.axhline(y=0, color='k', linewidth=0.5)
        ax.axvline(x=0, color='k', linewidth=0.5)
        ax.grid(True, alpha=0.3)
        ax.set_aspect('equal')
        ax.legend()
        ax.set_title(f"{title}\n\nTransformation Matrix:\n{transformation_matrix}", 
                    fontsize=12, fontweight='bold')
        
        canvas = FigureCanvasTkAgg(fig, self.graphics_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def get_shape(self):
        # Create a simple square
        return np.array([[0, 2, 2, 0, 0],
                        [0, 0, 2, 2, 0]])
    
    def apply_rotation(self):
        try:
            angle = float(self.rotation_angle.get())
            theta = np.radians(angle)
            
            rotation_matrix = np.array([
                [np.cos(theta), -np.sin(theta)],
                [np.sin(theta), np.cos(theta)]
            ])
            
            shape = self.get_shape()
            rotated = rotation_matrix @ shape
            
            self.plot_transformation(shape, rotated, 
                                    f"Rotation by {angle}°", rotation_matrix)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def apply_scaling(self):
        try:
            scale = float(self.scale_factor.get())
            
            scaling_matrix = np.array([
                [scale, 0],
                [0, scale]
            ])
            
            shape = self.get_shape()
            scaled = scaling_matrix @ shape
            
            self.plot_transformation(shape, scaled, 
                                    f"Scaling by {scale}x", scaling_matrix)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def apply_shearing(self):
        try:
            shear = float(self.shear_factor.get())
            
            shearing_matrix = np.array([
                [1, shear],
                [0, 1]
            ])
            
            shape = self.get_shape()
            sheared = shearing_matrix @ shape
            
            self.plot_transformation(shape, sheared, 
                                    f"Shearing by {shear}", shearing_matrix)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def apply_all_transforms(self):
        try:
            angle = float(self.rotation_angle.get())
            scale = float(self.scale_factor.get())
            shear = float(self.shear_factor.get())
            theta = np.radians(angle)
            
            rotation = np.array([[np.cos(theta), -np.sin(theta)],
                               [np.sin(theta), np.cos(theta)]])
            scaling = np.array([[scale, 0], [0, scale]])
            shearing = np.array([[1, shear], [0, 1]])
            
            combined = shearing @ scaling @ rotation
            
            shape = self.get_shape()
            transformed = combined @ shape
            
            self.plot_transformation(shape, transformed, 
                                    "Combined Transformation", combined)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    # ==================== Least Squares ====================
    def fit_linear(self):
        try:
            x = np.array([float(i) for i in self.ls_x.get().split(',')])
            y = np.array([float(i) for i in self.ls_y.get().split(',')])
            
            # Least squares solution
            A = np.vstack([x, np.ones(len(x))]).T
            m, c = np.linalg.lstsq(A, y, rcond=None)[0]
            
            # Results
            result = "LINEAR LEAST SQUARES FIT\n" + "=" * 60 + "\n"
            result += f"Data points: {len(x)}\n"
            result += f"Fitted line: y = {m:.4f}x + {c:.4f}\n\n"
            result += f"Slope (m): {m:.6f}\n"
            result += f"Intercept (c): {c:.6f}\n\n"
            
            # Error analysis
            y_pred = m * x + c
            residuals = y - y_pred
            ss_res = np.sum(residuals**2)
            ss_tot = np.sum((y - np.mean(y))**2)
            r_squared = 1 - (ss_res / ss_tot)
            
            result += f"R² (coefficient of determination): {r_squared:.6f}\n"
            result += f"Root Mean Square Error: {np.sqrt(np.mean(residuals**2)):.6f}\n"
            
            self.ls_result.delete('1.0', tk.END)
            self.ls_result.insert('1.0', result)
            
            # Plot
            for widget in self.ls_canvas_frame.winfo_children():
                widget.destroy()
                
            fig = Figure(figsize=(6, 5))
            ax = fig.add_subplot(111)
            
            ax.scatter(x, y, color='blue', s=100, label='Data', zorder=5)
            x_line = np.linspace(x.min(), x.max(), 100)
            ax.plot(x_line, m * x_line + c, 'r-', linewidth=2, 
                   label=f'y = {m:.2f}x + {c:.2f}')
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title(f'Linear Fit (R² = {r_squared:.4f})', fontweight='bold')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            canvas = FigureCanvasTkAgg(fig, self.ls_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    def fit_polynomial(self):
        try:
            x = np.array([float(i) for i in self.ls_x.get().split(',')])
            y = np.array([float(i) for i in self.ls_y.get().split(',')])
            degree = int(self.poly_degree.get())
            
            # Polynomial fit
            coeffs = np.polyfit(x, y, degree)
            poly = np.poly1d(coeffs)
            
            # Results
            result = f"POLYNOMIAL LEAST SQUARES FIT (Degree {degree})\n"
            result += "=" * 60 + "\n"
            result += f"Data points: {len(x)}\n\n"
            result += "Polynomial coefficients (highest to lowest degree):\n"
            for i, coef in enumerate(coeffs):
                power = degree - i
                result += f"  x^{power}: {coef:.6f}\n"
            
            result += f"\nPolynomial: {poly}\n\n"
            
            # Error analysis
            y_pred = poly(x)
            residuals = y - y_pred
            ss_res = np.sum(residuals**2)
            ss_tot = np.sum((y - np.mean(y))**2)
            r_squared = 1 - (ss_res / ss_tot)
            
            result += f"R²: {r_squared:.6f}\n"
            result += f"RMSE: {np.sqrt(np.mean(residuals**2)):.6f}\n"
            
            self.ls_result.delete('1.0', tk.END)
            self.ls_result.insert('1.0', result)
            
            # Plot
            for widget in self.ls_canvas_frame.winfo_children():
                widget.destroy()
                
            fig = Figure(figsize=(6, 5))
            ax = fig.add_subplot(111)
            
            ax.scatter(x, y, color='blue', s=100, label='Data', zorder=5)
            x_line = np.linspace(x.min(), x.max(), 200)
            ax.plot(x_line, poly(x_line), 'r-', linewidth=2, 
                   label=f'Degree {degree} polynomial')
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title(f'Polynomial Fit (R² = {r_squared:.4f})', fontweight='bold')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            canvas = FigureCanvasTkAgg(fig, self.ls_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
            
    # ==================== Eigenvalues ====================
    def calculate_eigenvalues(self):
        try:
            A = self.parse_matrix(self.eigen_matrix)
            eigenvalues, eigenvectors = np.linalg.eig(A)
            
            result = "\n" + "═"*90 + "\n"
            result += "│" + " "*15 + "EIGENVALUE & EIGENVECTOR ANALYSIS" + " "*15 + "│\n"
            result += "│" + " "*12 + "Complete Professional Explanation" + " "*12 + "│\n"
            result += "═"*90 + "\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  📚 CONCEPT: What are Eigenvalues & Eigenvectors?                       ║\n"
            result += "║                                                                          ║\n"
            result += "║  Imagine you have a transformation (matrix) that changes vectors.       ║\n"
            result += "║  Most vectors change BOTH in direction AND size.                        ║\n"
            result += "║                                                                          ║\n"
            result += "║  BUT! Some special vectors only change in SIZE, not direction!          ║\n"
            result += "║  → These special vectors = EIGENVECTORS                                 ║\n"
            result += "║  → How much they stretch/shrink = EIGENVALUES                           ║\n"
            result += "║                                                                          ║\n"
            result += "║  Mathematical Formula: A·v = λ·v                                        ║\n"
            result += "║    where: A = matrix (transformation)                                   ║\n"
            result += "║           v = eigenvector (special direction)                           ║\n"
            result += "║           λ = eigenvalue (scaling factor)                               ║\n"
            result += "║                                                                          ║\n"
            result += "║  📌 Real-World Applications:                                            ║\n"
            result += "║    • Google PageRank (web page importance)                              ║\n"
            result += "║    • Stability Analysis (will bridge collapse?)                         ║\n"
            result += "║    • Quantum Mechanics (energy levels)                                  ║\n"
            result += "║    • Face Recognition (principal components)                            ║\n"
            result += "║    • Vibration Analysis (natural frequencies)                           ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "━"*90 + "\n"
            result += "GIVEN MATRIX:\n"
            result += "━"*90 + "\n\n"
            result += f"Matrix A:\n{A}\n\n"
            result += f"Matrix size: {A.shape[0]}×{A.shape[1]}\n\n"
            
            result += "╔" + "═"*88 + "╗\n"
            result += "║  🔍 METHOD: How to Find Eigenvalues & Eigenvectors                      ║\n"
            result += "║                                                                          ║\n"
            result += "║  STEP 1: Find Characteristic Equation                                   ║\n"
            result += "║    Formula: det(A - λI) = 0                                             ║\n"
            result += "║    where I = identity matrix                                            ║\n"
            result += "║    This gives us a polynomial equation to solve for λ                   ║\n"
            result += "║                                                                          ║\n"
            result += "║  STEP 2: Solve the Characteristic Equation                              ║\n"
            result += "║    Roots of polynomial = eigenvalues (λ values)                         ║\n"
            result += "║                                                                          ║\n"
            result += "║  STEP 3: For Each Eigenvalue, Find Eigenvector                          ║\n"
            result += "║    Solve: (A - λI)·v = 0                                                ║\n"
            result += "║    This gives us the eigenvector v                                      ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            if A.shape[0] == 2:
                result += "━"*90 + "\n"
                result += "DETAILED CALCULATION (For 2×2 Matrix):\n"
                result += "━"*90 + "\n\n"
                result += "Step 1: Form Characteristic Equation\n"
                result += "-"*90 + "\n\n"
                result += f"Matrix A:\n  [[{A[0,0]}, {A[0,1]}]\n   [{A[1,0]}, {A[1,1]}]]\n\n"
                result += "Subtract λ from diagonal:\n"
                result += f"A - λI = [[{A[0,0]}-λ, {A[0,1]}]\n          [{A[1,0]}, {A[1,1]}-λ]]\n\n"
                
                trace = np.trace(A)
                det = np.linalg.det(A)
                result += "Characteristic equation:\n"
                result += "  det(A - λI) = 0\n"
                result += f"  λ² - (trace)λ + det = 0\n"
                result += f"  λ² - ({trace})λ + ({det}) = 0\n\n"
                result += "This is a quadratic equation! Solve using quadratic formula:\n"
                result += "  λ = [trace ± √(trace² - 4·det)] / 2\n\n"
            
            result += "="*90 + "\n"
            result += "COMPUTED EIGENVALUES & EIGENVECTORS:\n"
            result += "="*90 + "\n\n"
            
            for i in range(len(eigenvalues)):
                result += "\n" + "┏" + "━"*88 + "┓\n"
                result += f"┃  EIGENVALUE #{i+1}: λ{i+1} = {eigenvalues[i]:.6f}" + " "*(65-len(f"{eigenvalues[i]:.6f}")) + "┃\n"
                result += "┗" + "━"*88 + "┛\n\n"
                
                result += "🔹 WHAT DOES THIS EIGENVALUE MEAN?\n"
                result += "-"*90 + "\n"
                if eigenvalues[i] > 1:
                    result += f"  → Vectors in this direction are STRETCHED by factor {eigenvalues[i]:.2f}\n"
                elif eigenvalues[i] == 1:
                    result += "  → Vectors in this direction UNCHANGED (no scaling)\n"
                elif eigenvalues[i] > 0:
                    result += f"  → Vectors in this direction are COMPRESSED to {eigenvalues[i]:.2f} of original\n"
                elif eigenvalues[i] < 0:
                    result += f"  → Vectors FLIP direction and scale by {abs(eigenvalues[i]):.2f}\n"
                result += "\n"
                
                result += f"🔹 CORRESPONDING EIGENVECTOR v{i+1}:\n"
                result += "-"*90 + "\n"
                result += f"  v{i+1} = {eigenvectors[:, i]}\n\n"
                result += "  Interpretation:\n"
                result += f"    • This is the SPECIAL DIRECTION that only gets scaled\n"
                result += f"    • When A transforms v{i+1}, it becomes λ{i+1}·v{i+1}\n"
                result += f"    • Direction unchanged, only magnitude changes!\n\n"
                
                # Show calculation
                result += "🔹 HOW WAS THIS FOUND?\n"
                result += "-"*90 + "\n"
                A_shifted = A - eigenvalues[i] * np.eye(A.shape[0])
                result += f"Step 1: Calculate (A - λ{i+1}I)\n"
                result += f"  A - {eigenvalues[i]:.6f}·I = \n{A_shifted}\n\n"
                result += f"Step 2: Solve (A - λ{i+1}I)·v = 0 to find v{i+1}\n"
                result += "  This gives us the null space of (A - λI)\n"
                result += f"  Solution: v{i+1} = {eigenvectors[:, i]}\n\n"
                
                # Verification
                result += "🔹 VERIFICATION: Let's Prove A·v{} = λ{}·v{}\n".format(i+1, i+1, i+1)
                result += "-"*90 + "\n\n"
                
                Av = A @ eigenvectors[:, i]
                lv = eigenvalues[i] * eigenvectors[:, i]
                
                result += f"Left Side: A·v{i+1}\n"
                result += "  Calculate matrix-vector multiplication:\n"
                if A.shape[0] == 2:
                    result += f"  [[{A[0,0]}, {A[0,1]}]   [{eigenvectors[0,i]:.6f}]\n"
                    result += f"   [{A[1,0]}, {A[1,1]}]] · [{eigenvectors[1,i]:.6f}]\n\n"
                result += f"  Result: A·v{i+1} = {Av}\n\n"
                
                result += f"Right Side: λ{i+1}·v{i+1}\n"
                result += f"  Scalar multiplication:\n"
                result += f"  {eigenvalues[i]:.6f} · {eigenvectors[:, i]}\n\n"
                result += f"  Result: λ{i+1}·v{i+1} = {lv}\n\n"
                
                error = np.linalg.norm(Av - lv)
                result += "Comparison:\n"
                result += f"  A·v{i+1}    = {Av}\n"
                result += f"  λ{i+1}·v{i+1} = {lv}\n"
                result += f"  Difference (error) = {error:.2e}\n\n"
                
                if error < 1e-10:
                    result += "  ✓✓✓ PERFECT MATCH! Verification SUCCESSFUL!\n"
                    result += "  This confirms v{} is indeed an eigenvector with eigenvalue λ{}!\n\n".format(i+1, i+1)
                
                result += "\n" + "━"*90 + "\n\n"
            
            # Important properties
            result += "\n" + "╔" + "═"*88 + "╗\n"
            result += "║  📊 IMPORTANT MATHEMATICAL PROPERTIES                                    ║\n"
            result += "╚" + "═"*88 + "╝\n\n"
            
            result += "Property 1: TRACE (Sum of Diagonal Elements)\n"
            result += "-"*90 + "\n"
            result += "  Theorem: Trace(A) = Sum of all eigenvalues\n\n"
            result += f"  Trace(A) = {np.trace(A):.6f}\n"
            result += f"  λ₁ + λ₂ + ... = {np.sum(eigenvalues):.6f}\n\n"
            diff = abs(np.trace(A) - np.sum(eigenvalues))
            result += f"  Difference: {diff:.2e}\n"
            if diff < 1e-10:
                result += "  ✓ Property VERIFIED!\n\n"
            
            result += "Property 2: DETERMINANT (Product Measure)\n"
            result += "-"*90 + "\n"
            result += "  Theorem: det(A) = Product of all eigenvalues\n\n"
            result += f"  det(A) = {np.linalg.det(A):.6f}\n"
            result += f"  λ₁ × λ₂ × ... = {np.prod(eigenvalues):.6f}\n\n"
            diff2 = abs(np.linalg.det(A) - np.prod(eigenvalues))
            result += f"  Difference: {diff2:.2e}\n"
            if diff2 < 1e-10:
                result += "  ✓ Property VERIFIED!\n\n"
            
            result += "WHY ARE THESE PROPERTIES TRUE?\n"
            result += "  • They come from fundamental matrix algebra theorems\n"
            result += "  • Used to verify correctness of eigenvalue calculations\n"
            result += "  • Connect eigenvalues to other matrix properties\n\n"
            
            result += "="*90 + "\n"
            result += "✓ EIGENVALUE ANALYSIS COMPLETE!\n"
            result += "="*90 + "\n\n"
            result += "Summary:\n"
            for i in range(len(eigenvalues)):
                result += f"  • Eigenvalue λ{i+1} = {eigenvalues[i]:.6f} with eigenvector v{i+1}\n"
            result += "\nThese eigenvalues tell us how the matrix transforms space!\n"
            
            self.eigen_result.delete('1.0', tk.END)
            self.eigen_result.insert('1.0', result)
            
        except Exception as e:
            self.show_error("Eigenvalue Calculation Error", str(e))
    
    # ==================== Helper Functions ====================
    
    def show_error(self, title, message):
        """Show user-friendly error with details"""
        error_msg = f"{title}\n\n"
        error_msg += "Error Details:\n"
        error_msg += f"{message}\n\n"
        error_msg += "Common Issues:\n"
        error_msg += "• Check if input format is correct (comma-separated values)\n"
        error_msg += "• Ensure all rows have same number of columns\n"
        error_msg += "• Verify that numbers are valid (no letters or special chars)\n"
        error_msg += "• For matrix operations, check dimensions are compatible\n"
        messagebox.showerror(title, error_msg)
    
    def validate_matrix(self, text, name="Matrix"):
        """Validate and parse matrix input"""
        try:
            matrix = np.array([[float(x.strip()) for x in row.split(',')] 
                              for row in text.strip().split('\n') if row.strip()])
            if matrix.size == 0:
                raise ValueError(f"{name} is empty!")
            return matrix
        except ValueError as e:
            raise ValueError(f"{name} format error: {str(e)}\nExpected format: comma-separated values, one row per line")
    
    # Load Example Functions
    def load_linear_example(self):
        """Load example for linear systems"""
        self.linear_matrix_a.delete('1.0', tk.END)
        self.linear_vector_b.delete('1.0', tk.END)
        self.linear_matrix_a.insert('1.0', "3, 2, -1\n2, -2, 4\n-1, 0.5, -1")
        self.linear_vector_b.insert('1.0', "1\n-2\n0")
        messagebox.showinfo("Example Loaded", "3×3 system example loaded!\nClick 'Solve System' to see the solution.")
    
    def load_matrix_example(self):
        """Load example for matrix operations"""
        self.matrix_a.delete('1.0', tk.END)
        self.matrix_b.delete('1.0', tk.END)
        self.matrix_a.insert('1.0', "1, 2, 3\n4, 5, 6\n7, 8, 10")
        self.matrix_b.insert('1.0', "2, 0, 1\n1, 3, 2\n0, 1, 4")
        messagebox.showinfo("Example Loaded", "3×3 matrices loaded!\nTry any operation button.")
    
    def load_graphics_example(self):
        """Load example values for graphics"""
        self.rotation_angle.delete(0, tk.END)
        self.scale_factor.delete(0, tk.END)
        self.shear_factor.delete(0, tk.END)
        self.translate_x.delete(0, tk.END)
        self.translate_y.delete(0, tk.END)
        self.rotation_angle.insert(0, "60")
        self.scale_factor.insert(0, "2.0")
        self.shear_factor.insert(0, "0.8")
        self.translate_x.insert(0, "3")
        self.translate_y.insert(0, "2")
        messagebox.showinfo("Example Loaded", "Example transformation values loaded!\nTry any transformation button.")
    
    def load_ls_example(self):
        """Load example for least squares"""
        self.ls_x.delete(0, tk.END)
        self.ls_y.delete(0, tk.END)
        self.poly_degree.delete(0, tk.END)
        self.ls_x.insert(0, "1, 2, 3, 4, 5, 6, 7, 8")
        self.ls_y.insert(0, "2.1, 3.9, 6.2, 7.8, 10.1, 12.3, 13.9, 16.2")
        self.poly_degree.insert(0, "2")
        messagebox.showinfo("Example Loaded", "Quadratic curve fitting example loaded!\nTry 'Polynomial Fit'.")
    
    def load_eigen_example(self):
        """Load example for eigenvalues"""
        self.eigen_matrix.delete('1.0', tk.END)
        self.eigen_matrix.insert('1.0', "5, 2\n2, 8")
        messagebox.showinfo("Example Loaded", "Symmetric 2×2 matrix loaded!\nClick 'Calculate' to see eigenvalues.")
    
    # Clear Input Functions
    def clear_linear_inputs(self):
        """Clear linear system inputs"""
        self.linear_matrix_a.delete('1.0', tk.END)
        self.linear_vector_b.delete('1.0', tk.END)
        self.linear_result.config(state=tk.NORMAL)
        self.linear_result.delete('1.0', tk.END)
        self.linear_result.config(state=tk.DISABLED)
    
    def clear_matrix_inputs(self):
        """Clear matrix inputs"""
        self.matrix_a.delete('1.0', tk.END)
        self.matrix_b.delete('1.0', tk.END)
        self.matrix_result.delete('1.0', tk.END)
    
    def clear_graphics_inputs(self):
        """Clear graphics inputs"""
        self.rotation_angle.delete(0, tk.END)
        self.scale_factor.delete(0, tk.END)
        self.shear_factor.delete(0, tk.END)
        self.translate_x.delete(0, tk.END)
        self.translate_y.delete(0, tk.END)
        # Clear canvas
        for widget in self.graphics_canvas_frame.winfo_children():
            widget.destroy()
    
    def clear_ls_inputs(self):
        """Clear least squares inputs"""
        self.ls_x.delete(0, tk.END)
        self.ls_y.delete(0, tk.END)
        self.poly_degree.delete(0, tk.END)
        self.ls_result.delete('1.0', tk.END)
        # Clear canvas
        for widget in self.ls_canvas_frame.winfo_children():
            widget.destroy()
    
    def clear_eigen_inputs(self):
        """Clear eigenvalue inputs"""
        self.eigen_matrix.delete('1.0', tk.END)
        self.eigen_result.delete('1.0', tk.END)
    
    # Export Functions
    def save_results(self, text_widget):
        """Save results to file"""
        try:
            content = text_widget.get('1.0', tk.END).strip()
            if not content:
                messagebox.showwarning("Nothing to Save", "No results to save!")
                return
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                initialfile=f"LA_Results_{timestamp}.txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
                title="Save Results"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("="*90 + "\n")
                    f.write("LINEAR ALGEBRA APPLICATION - RESULTS\n")
                    f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("="*90 + "\n\n")
                    f.write(content)
                messagebox.showinfo("Saved!", f"Results saved to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save file:\n{str(e)}")
    
    def copy_to_clipboard(self, text_widget):
        """Copy results to clipboard"""
        try:
            content = text_widget.get('1.0', tk.END).strip()
            if not content:
                messagebox.showwarning("Nothing to Copy", "No results to copy!")
                return
            
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self.root.update()  # Keep the clipboard content
            messagebox.showinfo("Copied!", "Results copied to clipboard!\nYou can paste them anywhere.")
        except Exception as e:
            messagebox.showerror("Copy Error", f"Could not copy to clipboard:\n{str(e)}")
    
    # New Matrix Operations
    def matrix_add(self):
        """Add two matrices with detailed explanation"""
        try:
            A_text = self.matrix_a.get('1.0', tk.END).strip()
            B_text = self.matrix_b.get('1.0', tk.END).strip()
            
            A = self.validate_matrix(A_text, "Matrix A")
            B = self.validate_matrix(B_text, "Matrix B")
            
            if A.shape != B.shape:
                raise ValueError(f"Matrix dimensions must match!\nA is {A.shape}, B is {B.shape}")
            
            result = "="*80 + "\n"
            result += "MATRIX ADDITION: A + B\n"
            result += "="*80 + "\n\n"
            
            result += "📚 CONCEPT:\n"
            result += "Matrix addition is element-by-element addition.\n"
            result += "Both matrices must have the same dimensions.\n\n"
            
            result += f"Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            result += f"Matrix B ({B.shape[0]}×{B.shape[1]}):\n{B}\n\n"
            
            result += "ELEMENT-BY-ELEMENT CALCULATION:\n"
            result += "-"*80 + "\n"
            
            C = A + B
            for i in range(A.shape[0]):
                for j in range(A.shape[1]):
                    result += f"C[{i+1},{j+1}] = A[{i+1},{j+1}] + B[{i+1},{j+1}] = {A[i,j]:.4f} + {B[i,j]:.4f} = {C[i,j]:.4f}\n"
            
            result += "\n" + "="*80 + "\n"
            result += f"RESULT: A + B =\n{C}\n"
            result += "="*80 + "\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', result)
            
        except Exception as e:
            self.show_error("Matrix Addition Error", str(e))
    
    def matrix_subtract(self):
        """Subtract two matrices with detailed explanation"""
        try:
            A_text = self.matrix_a.get('1.0', tk.END).strip()
            B_text = self.matrix_b.get('1.0', tk.END).strip()
            
            A = self.validate_matrix(A_text, "Matrix A")
            B = self.validate_matrix(B_text, "Matrix B")
            
            if A.shape != B.shape:
                raise ValueError(f"Matrix dimensions must match!\nA is {A.shape}, B is {B.shape}")
            
            result = "="*80 + "\n"
            result += "MATRIX SUBTRACTION: A - B\n"
            result += "="*80 + "\n\n"
            
            result += "📚 CONCEPT:\n"
            result += "Matrix subtraction is element-by-element subtraction.\n"
            result += "Both matrices must have the same dimensions.\n\n"
            
            result += f"Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            result += f"Matrix B ({B.shape[0]}×{B.shape[1]}):\n{B}\n\n"
            
            result += "ELEMENT-BY-ELEMENT CALCULATION:\n"
            result += "-"*80 + "\n"
            
            C = A - B
            for i in range(A.shape[0]):
                for j in range(A.shape[1]):
                    result += f"C[{i+1},{j+1}] = A[{i+1},{j+1}] - B[{i+1},{j+1}] = {A[i,j]:.4f} - {B[i,j]:.4f} = {C[i,j]:.4f}\n"
            
            result += "\n" + "="*80 + "\n"
            result += f"RESULT: A - B =\n{C}\n"
            result += "="*80 + "\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', result)
            
        except Exception as e:
            self.show_error("Matrix Subtraction Error", str(e))
    
    def matrix_transpose(self):
        """Calculate matrix transpose with detailed explanation"""
        try:
            A_text = self.matrix_a.get('1.0', tk.END).strip()
            A = self.validate_matrix(A_text, "Matrix A")
            
            result = "="*80 + "\n"
            result += "MATRIX TRANSPOSE: Aᵀ\n"
            result += "="*80 + "\n\n"
            
            result += "📚 CONCEPT:\n"
            result += "Transpose flips a matrix over its diagonal.\n"
            result += "Rows become columns and columns become rows.\n"
            result += "Formula: (Aᵀ)[i,j] = A[j,i]\n\n"
            
            result += f"Original Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            
            A_T = A.T
            
            result += "TRANSFORMATION:\n"
            result += "-"*80 + "\n"
            for i in range(A.shape[0]):
                for j in range(A.shape[1]):
                    result += f"A[{i+1},{j+1}] = {A[i,j]:.4f}  →  Aᵀ[{j+1},{i+1}] = {A_T[j,i]:.4f}\n"
            
            result += "\n" + "="*80 + "\n"
            result += f"RESULT: Aᵀ ({A_T.shape[0]}×{A_T.shape[1]}) =\n{A_T}\n"
            result += "="*80 + "\n\n"
            
            result += "PROPERTIES:\n"
            result += "• (Aᵀ)ᵀ = A (transpose of transpose is original)\n"
            result += "• (A + B)ᵀ = Aᵀ + Bᵀ\n"
            result += "• (AB)ᵀ = Bᵀ Aᵀ (order reverses!)\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', result)
            
        except Exception as e:
            self.show_error("Matrix Transpose Error", str(e))
    
    def matrix_trace(self):
        """Calculate matrix trace with detailed explanation"""
        try:
            A_text = self.matrix_a.get('1.0', tk.END).strip()
            A = self.validate_matrix(A_text, "Matrix A")
            
            if A.shape[0] != A.shape[1]:
                raise ValueError(f"Trace only defined for square matrices!\nYour matrix is {A.shape[0]}×{A.shape[1]}")
            
            result = "="*80 + "\n"
            result += "MATRIX TRACE: tr(A)\n"
            result += "="*80 + "\n\n"
            
            result += "📚 CONCEPT:\n"
            result += "The trace is the sum of diagonal elements.\n"
            result += "Only defined for square matrices (n×n).\n"
            result += "Formula: tr(A) = a₁₁ + a₂₂ + ... + aₙₙ\n\n"
            
            result += f"Matrix A ({A.shape[0]}×{A.shape[1]}):\n{A}\n\n"
            
            result += "DIAGONAL ELEMENTS:\n"
            result += "-"*80 + "\n"
            trace = 0
            for i in range(A.shape[0]):
                result += f"a[{i+1},{i+1}] = {A[i,i]:.6f}\n"
                trace += A[i,i]
            
            result += "\n" + "="*80 + "\n"
            result += "TRACE CALCULATION:\n"
            terms = " + ".join([f"{A[i,i]:.6f}" for i in range(A.shape[0])])
            result += f"tr(A) = {terms}\n"
            result += f"tr(A) = {trace:.6f}\n"
            result += "="*80 + "\n\n"
            
            result += "PROPERTIES:\n"
            result += "• tr(A + B) = tr(A) + tr(B)\n"
            result += "• tr(cA) = c·tr(A) for scalar c\n"
            result += "• tr(AB) = tr(BA)\n"
            result += "• tr(A) = sum of eigenvalues\n"
            
            self.matrix_result.delete('1.0', tk.END)
            self.matrix_result.insert('1.0', result)
            
        except Exception as e:
            self.show_error("Matrix Trace Error", str(e))
    
    # New Graphics Transformations
    def apply_translation(self):
        """Apply translation transformation"""
        try:
            tx = float(self.translate_x.get())
            ty = float(self.translate_y.get())
            
            # Original shape (square)
            square = np.array([[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]).T
            
            # Translation (add to each point)
            translated = square + np.array([[tx], [ty]])
            
            # Plot
            fig = Figure(figsize=(8, 6))
            ax = fig.add_subplot(111)
            
            ax.plot(square[0], square[1], 'b-o', linewidth=2, markersize=8, label='Original')
            ax.plot(translated[0], translated[1], 'r-s', linewidth=2, markersize=8, label=f'Translated by ({tx}, {ty})')
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title(f'2D Translation: Shift by ({tx}, {ty})', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=10)
            ax.axis('equal')
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5)
            
            for widget in self.graphics_canvas_frame.winfo_children():
                widget.destroy()
            
            canvas = FigureCanvasTkAgg(fig, self.graphics_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            messagebox.showinfo("Translation Applied", 
                              f"Translation Vector: ({tx}, {ty})\\n"
                              "Every point moved by this amount!")
            
        except Exception as e:
            self.show_error("Translation Error", str(e))
    
    def apply_reflection_x(self):
        """Apply reflection across X-axis"""
        try:
            # Reflection matrix for X-axis
            reflect_matrix = np.array([[1, 0], [0, -1]])
            
            # Original shape
            square = np.array([[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]).T
            reflected = reflect_matrix @ square
            
            # Plot
            fig = Figure(figsize=(8, 6))
            ax = fig.add_subplot(111)
            
            ax.plot(square[0], square[1], 'b-o', linewidth=2, markersize=8, label='Original')
            ax.plot(reflected[0], reflected[1], 'g-^', linewidth=2, markersize=8, label='Reflected (X-axis)')
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title('2D Reflection: Mirror across X-axis', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=10)
            ax.axis('equal')
            ax.axhline(y=0, color='r', linewidth=2, linestyle='--', label='Mirror line')
            ax.axvline(x=0, color='k', linewidth=0.5)
            
            for widget in self.graphics_canvas_frame.winfo_children():
                widget.destroy()
            
            canvas = FigureCanvasTkAgg(fig, self.graphics_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            messagebox.showinfo("Reflection Applied", 
                              "Reflection Matrix:\\n[[1, 0],\\n [0, -1]]\\n\\n"
                              "Effect: Y-coordinates flipped!")
            
        except Exception as e:
            self.show_error("Reflection Error", str(e))
    
    def apply_reflection_y(self):
        """Apply reflection across Y-axis"""
        try:
            # Reflection matrix for Y-axis
            reflect_matrix = np.array([[-1, 0], [0, 1]])
            
            # Original shape
            square = np.array([[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]).T
            reflected = reflect_matrix @ square
            
            # Plot
            fig = Figure(figsize=(8, 6))
            ax = fig.add_subplot(111)
            
            ax.plot(square[0], square[1], 'b-o', linewidth=2, markersize=8, label='Original')
            ax.plot(reflected[0], reflected[1], 'm-d', linewidth=2, markersize=8, label='Reflected (Y-axis)')
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title('2D Reflection: Mirror across Y-axis', fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=10)
            ax.axis('equal')
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='r', linewidth=2, linestyle='--', label='Mirror line')
            
            for widget in self.graphics_canvas_frame.winfo_children():
                widget.destroy()
            
            canvas = FigureCanvasTkAgg(fig, self.graphics_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            messagebox.showinfo("Reflection Applied", 
                              "Reflection Matrix:\\n[[-1, 0],\\n [0, 1]]\\n\\n"
                              "Effect: X-coordinates flipped!")
            
        except Exception as e:
            self.show_error("Reflection Error", str(e))
    
    def apply_combined_transforms(self):
        """Apply rotation + scaling combined"""
        try:
            angle = float(self.rotation_angle.get())
            scale = float(self.scale_factor.get())
            
            theta = np.radians(angle)
            
            # Individual matrices
            rotation_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                                       [np.sin(theta), np.cos(theta)]])
            scaling_matrix = np.array([[scale, 0], [0, scale]])
            
            # Combined: first rotate, then scale
            combined_matrix = scaling_matrix @ rotation_matrix
            
            # Original shape
            square = np.array([[0, 0], [2, 0], [2, 2], [0, 2], [0, 0]]).T
            
            # Apply transformations
            rotated = rotation_matrix @ square
            final = combined_matrix @ square
            
            # Plot
            fig = Figure(figsize=(10, 6))
            ax = fig.add_subplot(111)
            
            ax.plot(square[0], square[1], 'b-o', linewidth=2, markersize=6, label='Original', alpha=0.7)
            ax.plot(rotated[0], rotated[1], 'g--^', linewidth=1.5, markersize=5, label=f'After Rotation ({angle}°)', alpha=0.6)
            ax.plot(final[0], final[1], 'r-s', linewidth=2.5, markersize=8, label=f'Final (Rotate + Scale {scale}×)', alpha=0.9)
            
            ax.set_xlabel('X', fontsize=12)
            ax.set_ylabel('Y', fontsize=12)
            ax.set_title(f'Combined Transformation: Rotation ({angle}°) + Scaling ({scale}×)', 
                        fontsize=14, fontweight='bold')
            ax.grid(True, alpha=0.3)
            ax.legend(fontsize=10)
            ax.axis('equal')
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5)
            
            for widget in self.graphics_canvas_frame.winfo_children():
                widget.destroy()
            
            canvas = FigureCanvasTkAgg(fig, self.graphics_canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            messagebox.showinfo("Combined Transformation", 
                              f"Step 1: Rotation by {angle}°\\n"
                              f"Step 2: Scaling by {scale}×\\n\\n"
                              "Matrix: M = Scale × Rotation\\n"
                              "(Order matters in matrix multiplication!)")
            
        except Exception as e:
            self.show_error("Combined Transform Error", str(e))
    
    def reset_graphics(self):
        """Reset graphics canvas"""
        for widget in self.graphics_canvas_frame.winfo_children():
            widget.destroy()
        messagebox.showinfo("Reset", "Graphics canvas cleared!")

def main():
    """Main function to run the application with welcome screen"""
    # Show welcome screen first
    WelcomeScreen()
    
    # After welcome screen closes, start main application
    root = tk.Tk()
    app = LinearAlgebraApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

