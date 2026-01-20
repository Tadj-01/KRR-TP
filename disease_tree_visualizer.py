import json
import tkinter as tk
from tkinter import filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.patches import FancyBboxPatch
import matplotlib.patches as mpatches


class DiseaseTreeVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Disease Diagnosis Tree Visualizer")
        self.root.geometry("1200x800")
        
        self.rules = []
        self.tree_data = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg="#f8fafc", pady=10)
        header_frame.pack(fill=tk.X)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="Disease Diagnosis Tree Visualizer",
            font=("Arial", 20, "bold"),
            bg="#f8fafc",
            fg="#1e293b"
        )
        title_label.pack()
        
        # Control Frame
        control_frame = tk.Frame(header_frame, bg="#f8fafc")
        control_frame.pack(pady=10)
        
        # Upload Button
        self.upload_btn = tk.Button(
            control_frame,
            text="Upload Rules JSON",
            command=self.load_rules,
            bg="#3b82f6",
            fg="white",
            font=("Arial", 11),
            padx=15,
            pady=8,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.upload_btn.grid(row=0, column=0, padx=5)
        
        # Goal Entry
        tk.Label(
            control_frame,
            text="Disease:",
            font=("Arial", 11),
            bg="#f8fafc"
        ).grid(row=0, column=1, padx=(15, 5))
        
        self.goal_entry = tk.Entry(
            control_frame,
            font=("Arial", 11),
            width=30,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.goal_entry.grid(row=0, column=2, padx=5)
        self.goal_entry.bind('<Return>', lambda e: self.analyze())
        
        # Analyze Button
        self.analyze_btn = tk.Button(
            control_frame,
            text="Analyze",
            command=self.analyze,
            bg="#10b981",
            fg="white",
            font=("Arial", 11),
            padx=15,
            pady=8,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.analyze_btn.grid(row=0, column=3, padx=5)
        
        # Status Label
        self.status_label = tk.Label(
            header_frame,
            text="No rules loaded",
            font=("Arial", 10),
            bg="#f8fafc",
            fg="#64748b"
        )
        self.status_label.pack()
        
        # Canvas Frame
        self.canvas_frame = tk.Frame(self.root)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Initial message
        self.initial_label = tk.Label(
            self.canvas_frame,
            text="Upload rules and enter a disease to begin\n\nThe tree will show the causes and diagnostic rules",
            font=("Arial", 14),
            fg="#94a3b8",
            bg="white"
        )
        self.initial_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    
    def load_rules(self):
        filename = filedialog.askopenfilename(
            title="Select Rules JSON File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    self.rules = json.load(f)
                
                # Add rule numbers to each rule
                for idx, rule in enumerate(self.rules):
                    rule['rule_number'] = f"R{idx + 1}"
                
                self.status_label.config(
                    text=f"{len(self.rules)} rules loaded",
                    fg="#059669"
                )
                messagebox.showinfo("Success", f"Loaded {len(self.rules)} rules successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load rules: {str(e)}")
    
    def backward_chaining(self, goal, rules, visited=None):
        if visited is None:
            visited = set()
        
        if goal in visited:
            return None
        
        visited.add(goal)
        
        node = {
            'name': goal,
            'children': [],
            'operator': None,
            'is_rule': False,
            'rule_number': None
        }
        
        applicable_rules = [r for r in rules if r.get('then') == goal]
        
        if not applicable_rules:
            return node
        
        # OR relationship (multiple rules for same goal)
        if len(applicable_rules) > 1:
            node['operator'] = 'OR'
            for rule in applicable_rules:
                causes = rule['if'] if isinstance(rule['if'], list) else [rule['if']]
                
                rule_node = {
                    'name': rule.get('rule_number', 'Rule'),
                    'is_rule': True,
                    'children': [],
                    'operator': 'AND' if isinstance(rule['if'], list) else None,
                    'rule_number': rule.get('id')
                }
                
                for cause in causes:
                    child = self.backward_chaining(cause, rules, visited.copy())
                    if child:
                        rule_node['children'].append(child)
                
                if rule_node['children']:
                    node['children'].append(rule_node)
        else:
            rule = applicable_rules[0]
            causes = rule['if'] if isinstance(rule['if'], list) else [rule['if']]
            
            node['operator'] = 'AND' if isinstance(rule['if'], list) else None
            node['rule_number'] = rule.get('rule_number')
            
            for cause in causes:
                child = self.backward_chaining(cause, rules, visited.copy())
                if child:
                    node['children'].append(child)
        
        return node
    
    def analyze(self):
        goal = self.goal_entry.get().strip()
        
        if not goal:
            messagebox.showwarning("Warning", "Please enter a disease name")
            return
        
        if not self.rules:
            messagebox.showwarning("Warning", "Please upload rules first")
            return
        
        self.tree_data = self.backward_chaining(goal, self.rules)
        
        if self.tree_data and self.tree_data['children']:
            self.draw_tree()
        else:
            messagebox.showinfo("No Results", "No rules found for this disease")
    
    def calculate_positions(self, node, x=0, y=0, level=0, width=1.5):
        node['x'] = x
        node['y'] = y
        
        if not node['children']:
            return width
        
        total_width = 0
        child_widths = []
        
        for child in node['children']:
            child_width = self.calculate_positions(child, 0, y - 1.5, level + 1, width)
            child_widths.append(child_width)
            total_width += child_width
        
        total_width += 0.5 * (len(node['children']) - 1)
        
        current_x = x - total_width / 2
        for i, child in enumerate(node['children']):
            child_x = current_x + child_widths[i] / 2
            child['x'] = child_x
            current_x += child_widths[i] + 0.5
        
        return max(total_width, width)
    
    def draw_tree(self):
        # Clear previous canvas
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()
        
        # Calculate positions
        self.calculate_positions(self.tree_data)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 8))
        ax.set_aspect('equal')
        
        # Draw tree
        self.draw_node(ax, self.tree_data)
        
        # Set limits
        all_x = []
        all_y = []
        self.get_all_positions(self.tree_data, all_x, all_y)
        
        margin = 1
        ax.set_xlim(min(all_x) - margin, max(all_x) + margin)
        ax.set_ylim(min(all_y) - margin, max(all_y) + margin)
        
        ax.axis('off')
        
        # Add legend
        disease_patch = mpatches.Patch(color='#dbeafe', label='Disease/Cause', edgecolor='#3b82f6', linewidth=2)
        rule_patch = mpatches.Patch(color='#fef3c7', label='Rule Number', edgecolor='#f59e0b', linewidth=2)
        and_patch = mpatches.Patch(color='white', label='AND: All conditions required')
        or_patch = mpatches.Patch(color='white', label='OR: Any condition sufficient')
        ax.legend(handles=[disease_patch, rule_patch, and_patch, or_patch], 
                 loc='upper left', fontsize=9)
        
        plt.tight_layout()
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Add toolbar
        toolbar = NavigationToolbar2Tk(canvas, self.canvas_frame)
        toolbar.update()
    
    def draw_node(self, ax, node):
        if not node:
            return
        
        # Draw connections to children
        for child in node['children']:
            # Draw line
            ax.plot([node['x'], child['x']], [node['y'], child['y']], 
                   'gray', linewidth=2, alpha=0.6, zorder=1)
            
            # Draw rule number on edge
            mid_x = (node['x'] + child['x']) / 2
            mid_y = (node['y'] + child['y']) / 2
            
            # Always show rule number on the edge leading to children
            if node['rule_number']:
                ax.text(mid_x, mid_y, node['rule_number'], 
                       fontsize=10, fontweight='bold', color='white',
                       ha='center', va='center',
                       bbox=dict(boxstyle='round,pad=0.4', facecolor='#059669', 
                               edgecolor='#047857', linewidth=2),
                       zorder=4)
            
            # Draw operator label (AND/OR) - offset from rule number
            if node['operator'] and len(node['children']) > 1:
                offset_x = 0.4 if node['rule_number'] else 0
                ax.text(mid_x + offset_x, mid_y, node['operator'], 
                       fontsize=11, fontweight='bold', color='white',
                       ha='center', va='center',
                       bbox=dict(boxstyle='round,pad=0.3', facecolor='#ef4444', 
                               edgecolor='#dc2626', linewidth=2),
                       zorder=4)
        
        # Draw node box
        box_width = 1.2
        box_height = 0.4
        
        color = '#fef3c7' if node['is_rule'] else '#dbeafe'
        edge_color = '#f59e0b' if node['is_rule'] else '#3b82f6'
        
        box = FancyBboxPatch(
            (node['x'] - box_width/2, node['y'] - box_height/2),
            box_width, box_height,
            boxstyle="round,pad=0.05",
            facecolor=color,
            edgecolor=edge_color,
            linewidth=2,
            zorder=2
        )
        ax.add_patch(box)
        
        # Draw text
        text = node['name']
        ax.text(node['x'], node['y'], text,
               fontsize=10, fontweight='bold', color='#1e293b',
               ha='center', va='center', zorder=3,
               wrap=True)
        
        # Recursively draw children
        for child in node['children']:
            self.draw_node(ax, child)
    
    def get_all_positions(self, node, all_x, all_y):
        if not node:
            return
        
        all_x.append(node['x'])
        all_y.append(node['y'])
        
        for child in node['children']:
            self.get_all_positions(child, all_x, all_y)


if __name__ == "__main__":
    root = tk.Tk()
    app = DiseaseTreeVisualizer(root)
    root.mainloop()