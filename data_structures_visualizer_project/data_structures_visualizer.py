"""
Data Structures Visualizer
A Tkinter-based GUI application for visualizing Stack, Queue, and Graph data structures.

Author: Yasmin Eid
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math


class DataStructureVisualizer:
    """Main application class that manages the GUI and data structure selection."""

    def __init__(self, root):
        """Initialize the main application window and components."""
        self.root = root
        self.root.title("Data Structures Visualizer")
        self.root.geometry("800x600")
        self.root.resizable(True, True)

        # Current data structure being visualized
        self.current_structure = None

        # Create the main interface
        self.setup_main_interface()

    def setup_main_interface(self):
        """Set up the main GUI interface with menu and canvas."""
        # Create menu frame
        menu_frame = tk.Frame(self.root, bg='lightgray', height=60)
        menu_frame.pack(fill='x', padx=5, pady=5)
        menu_frame.pack_propagate(False)

        # Title label
        title_label = tk.Label(menu_frame, text="Data Structures Visualizer",
                               font=('Arial', 16, 'bold'), bg='lightgray')
        title_label.pack(side='left', padx=10, pady=15)

        # Data structure selection buttons
        tk.Button(menu_frame, text="Stack", command=self.show_stack,
                  bg='lightblue', font=('Arial', 10)).pack(side='right', padx=5, pady=15)
        tk.Button(menu_frame, text="Queue", command=self.show_queue,
                  bg='lightgreen', font=('Arial', 10)).pack(side='right', padx=5, pady=15)
        tk.Button(menu_frame, text="Graph", command=self.show_graph,
                  bg='lightcoral', font=('Arial', 10)).pack(side='right', padx=5, pady=15)

        # Create main content frame
        self.content_frame = tk.Frame(self.root)
        self.content_frame.pack(fill='both', expand=True, padx=5, pady=5)

        # Initial welcome message
        self.show_welcome()

    def show_welcome(self):
        """Display welcome message when app starts."""
        self.clear_content()
        welcome_label = tk.Label(self.content_frame,
                                 text="Welcome to Data Structures Visualizer!\n\nSelect a data structure from the menu above to begin.",
                                 font=('Arial', 14), justify='center')
        welcome_label.pack(expand=True)

    def clear_content(self):
        """Clear the current content frame."""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.current_structure = None

    def show_stack(self):
        """Show the stack visualizer."""
        self.clear_content()
        self.current_structure = StackVisualizer(self.content_frame)

    def show_queue(self):
        """Show the queue visualizer."""
        self.clear_content()
        self.current_structure = QueueVisualizer(self.content_frame)

    def show_graph(self):
        """Show the graph visualizer."""
        self.clear_content()
        self.current_structure = GraphVisualizer(self.content_frame)


class StackVisualizer:
    """Class for visualizing Stack data structure operations."""

    def __init__(self, parent):
        """Initialize the stack visualizer with GUI components."""
        self.parent = parent
        self.stack = []  # Internal stack data structure

        # Create GUI components
        self.setup_gui()
        self.draw_stack()

    def setup_gui(self):
        """Set up the GUI components for stack operations."""
        # Control frame
        control_frame = tk.Frame(self.parent, bg='lightblue', height=100)
        control_frame.pack(fill='x', padx=5, pady=5)
        control_frame.pack_propagate(False)

        # Title
        title_label = tk.Label(control_frame, text="Stack Visualizer",
                               font=('Arial', 14, 'bold'), bg='lightblue')
        title_label.pack(pady=5)

        # Input frame
        input_frame = tk.Frame(control_frame, bg='lightblue')
        input_frame.pack()

        tk.Label(input_frame, text="Value:", bg='lightblue').pack(side='left', padx=5)
        self.entry = tk.Entry(input_frame, width=10)
        self.entry.pack(side='left', padx=5)

        # Bind Enter key to push operation
        self.entry.bind('<Return>', lambda e: self.push())

        # Buttons
        button_frame = tk.Frame(control_frame, bg='lightblue')
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Push", command=self.push,
                  bg='green', fg='white', font=('Arial', 10)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Pop", command=self.pop,
                  bg='red', fg='white', font=('Arial', 10)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Clear", command=self.clear,
                  bg='orange', fg='white', font=('Arial', 10)).pack(side='left', padx=5)

        # Canvas for visualization
        self.canvas = tk.Canvas(self.parent, bg='white', height=400)
        self.canvas.pack(fill='both', expand=True, padx=5, pady=5)

    def push(self):
        """Add an element to the top of the stack."""
        value = self.entry.get().strip()
        if not value:
            messagebox.showwarning("Input Error", "Please enter a value to push!")
            return

        self.stack.append(value)
        self.entry.delete(0, 'end')  # Clear input field
        self.draw_stack()

    def pop(self):
        """Remove and return the top element from the stack."""
        if not self.stack:
            messagebox.showwarning("Stack Empty", "Cannot pop from an empty stack!")
            return

        popped_value = self.stack.pop()
        self.draw_stack()
        messagebox.showinfo("Popped Value", f"Popped: {popped_value}")

    def clear(self):
        """Clear all elements from the stack."""
        self.stack.clear()
        self.draw_stack()

    def draw_stack(self):
        """Draw the current state of the stack on the canvas."""
        self.canvas.delete("all")  # Clear canvas

        if not self.stack:
            # Show empty stack message
            self.canvas.create_text(400, 200, text="Stack is empty",
                                    font=('Arial', 16), fill='gray')
            return

        # Draw stack elements as boxes
        box_width = 80
        box_height = 40
        x_center = 400  # Center of canvas
        y_start = 350  # Start from bottom

        for i, value in enumerate(self.stack):
            y = y_start - (i * (box_height + 5))  # Stack grows upward
            x = x_center - box_width // 2

            # Draw box
            self.canvas.create_rectangle(x, y - box_height, x + box_width, y,
                                         fill='lightblue', outline='black', width=2)

            # Draw value text
            self.canvas.create_text(x_center, y - box_height // 2, text=str(value),
                                    font=('Arial', 12, 'bold'))

            # Draw "TOP" label for the top element
            if i == len(self.stack) - 1:
                self.canvas.create_text(x_center + box_width + 20, y - box_height // 2,
                                        text="← TOP", font=('Arial', 10), fill='red')


class QueueVisualizer:
    """Class for visualizing Queue data structure operations."""

    def __init__(self, parent):
        """Initialize the queue visualizer with GUI components."""
        self.parent = parent
        self.queue = []  # Internal queue data structure

        # Create GUI components
        self.setup_gui()
        self.draw_queue()

    def setup_gui(self):
        """Set up the GUI components for queue operations."""
        # Control frame
        control_frame = tk.Frame(self.parent, bg='lightgreen', height=100)
        control_frame.pack(fill='x', padx=5, pady=5)
        control_frame.pack_propagate(False)

        # Title
        title_label = tk.Label(control_frame, text="Queue Visualizer",
                               font=('Arial', 14, 'bold'), bg='lightgreen')
        title_label.pack(pady=5)

        # Input frame
        input_frame = tk.Frame(control_frame, bg='lightgreen')
        input_frame.pack()

        tk.Label(input_frame, text="Value:", bg='lightgreen').pack(side='left', padx=5)
        self.entry = tk.Entry(input_frame, width=10)
        self.entry.pack(side='left', padx=5)

        # Bind Enter key to enqueue operation
        self.entry.bind('<Return>', lambda e: self.enqueue())

        # Buttons
        button_frame = tk.Frame(control_frame, bg='lightgreen')
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Enqueue", command=self.enqueue,
                  bg='green', fg='white', font=('Arial', 10)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Dequeue", command=self.dequeue,
                  bg='red', fg='white', font=('Arial', 10)).pack(side='left', padx=5)
        tk.Button(button_frame, text="Clear", command=self.clear,
                  bg='orange', fg='white', font=('Arial', 10)).pack(side='left', padx=5)

        # Canvas for visualization
        self.canvas = tk.Canvas(self.parent, bg='white', height=400)
        self.canvas.pack(fill='both', expand=True, padx=5, pady=5)

    def enqueue(self):
        """Add an element to the rear of the queue."""
        value = self.entry.get().strip()
        if not value:
            messagebox.showwarning("Input Error", "Please enter a value to enqueue!")
            return

        self.queue.append(value)
        self.entry.delete(0, 'end')  # Clear input field
        self.draw_queue()

    def dequeue(self):
        """Remove and return the front element from the queue."""
        if not self.queue:
            messagebox.showwarning("Queue Empty", "Cannot dequeue from an empty queue!")
            return

        dequeued_value = self.queue.pop(0)  # Remove from front
        self.draw_queue()
        messagebox.showinfo("Dequeued Value", f"Dequeued: {dequeued_value}")

    def clear(self):
        """Clear all elements from the queue."""
        self.queue.clear()
        self.draw_queue()

    def draw_queue(self):
        """Draw the current state of the queue on the canvas."""
        self.canvas.delete("all")  # Clear canvas

        if not self.queue:
            # Show empty queue message
            self.canvas.create_text(400, 200, text="Queue is empty",
                                    font=('Arial', 16), fill='gray')
            return

        # Draw queue elements as boxes horizontally
        box_width = 60
        box_height = 40
        y_center = 200  # Middle of canvas
        total_width = len(self.queue) * (box_width + 10) - 10
        x_start = (800 - total_width) // 2  # Center horizontally

        for i, value in enumerate(self.queue):
            x = x_start + i * (box_width + 10)

            # Draw box
            self.canvas.create_rectangle(x, y_center - box_height // 2,
                                         x + box_width, y_center + box_height // 2,
                                         fill='lightgreen', outline='black', width=2)

            # Draw value text
            self.canvas.create_text(x + box_width // 2, y_center, text=str(value),
                                    font=('Arial', 10, 'bold'))

            # Draw arrows between elements
            if i < len(self.queue) - 1:
                arrow_x = x + box_width + 5
                self.canvas.create_line(arrow_x, y_center, arrow_x + 10, y_center,
                                        arrow=tk.LAST, width=2)

        # Draw FRONT and REAR labels
        if self.queue:
            # FRONT label
            front_x = x_start + box_width // 2
            self.canvas.create_text(front_x, y_center - 60, text="FRONT",
                                    font=('Arial', 10), fill='blue')
            self.canvas.create_line(front_x, y_center - 50, front_x, y_center - 25,
                                    arrow=tk.LAST, fill='blue')

            # REAR label
            rear_x = x_start + (len(self.queue) - 1) * (box_width + 10) + box_width // 2
            self.canvas.create_text(rear_x, y_center + 60, text="REAR",
                                    font=('Arial', 10), fill='red')
            self.canvas.create_line(rear_x, y_center + 50, rear_x, y_center + 25,
                                    arrow=tk.LAST, fill='red')


class GraphVisualizer:
    """Class for visualizing Graph data structure operations."""

    def __init__(self, parent):
        """Initialize the graph visualizer with GUI components."""
        self.parent = parent
        self.nodes = {}  # Dictionary to store node positions {node_id: (x, y)}
        self.edges = set()  # Set to store edges as tuples (node1, node2)
        self.node_radius = 20
        self.selected_nodes = []  # For edge creation

        # Create GUI components
        self.setup_gui()
        self.draw_graph()

    def setup_gui(self):
        """Set up the GUI components for graph operations."""
        # Control frame
        control_frame = tk.Frame(self.parent, bg='lightcoral', height=120)
        control_frame.pack(fill='x', padx=5, pady=5)
        control_frame.pack_propagate(False)

        # Title
        title_label = tk.Label(control_frame, text="Graph Visualizer",
                               font=('Arial', 14, 'bold'), bg='lightcoral')
        title_label.pack(pady=5)

        # Input frame for nodes
        input_frame = tk.Frame(control_frame, bg='lightcoral')
        input_frame.pack()

        tk.Label(input_frame, text="Node ID:", bg='lightcoral').pack(side='left', padx=5)
        self.node_entry = tk.Entry(input_frame, width=8)
        self.node_entry.pack(side='left', padx=5)

        tk.Button(input_frame, text="Add Node", command=self.add_node,
                  bg='blue', fg='white', font=('Arial', 9)).pack(side='left', padx=5)

        # Input frame for edges
        edge_frame = tk.Frame(control_frame, bg='lightcoral')
        edge_frame.pack(pady=2)

        tk.Label(edge_frame, text="From:", bg='lightcoral').pack(side='left', padx=2)
        self.from_entry = tk.Entry(edge_frame, width=6)
        self.from_entry.pack(side='left', padx=2)

        tk.Label(edge_frame, text="To:", bg='lightcoral').pack(side='left', padx=2)
        self.to_entry = tk.Entry(edge_frame, width=6)
        self.to_entry.pack(side='left', padx=2)

        tk.Button(edge_frame, text="Add Edge", command=self.add_edge,
                  bg='green', fg='white', font=('Arial', 9)).pack(side='left', padx=5)
        tk.Button(edge_frame, text="Clear Graph", command=self.clear_graph,
                  bg='orange', fg='white', font=('Arial', 9)).pack(side='left', padx=5)

        # Canvas for visualization
        self.canvas = tk.Canvas(self.parent, bg='white', height=400)
        self.canvas.pack(fill='both', expand=True, padx=5, pady=5)

        # Bind canvas click for interactive node placement
        self.canvas.bind("<Button-1>", self.on_canvas_click)

    def add_node(self):
        """Add a node to the graph."""
        node_id = self.node_entry.get().strip()
        if not node_id:
            messagebox.showwarning("Input Error", "Please enter a node ID!")
            return

        if node_id in self.nodes:
            messagebox.showwarning("Duplicate Node", f"Node '{node_id}' already exists!")
            return

        # Place node at a random position (will be improved with click placement)
        import random
        x = random.randint(50, 750)
        y = random.randint(50, 350)

        self.nodes[node_id] = (x, y)
        self.node_entry.delete(0, 'end')
        self.draw_graph()

    def add_edge(self):
        """Add an edge between two nodes."""
        from_node = self.from_entry.get().strip()
        to_node = self.to_entry.get().strip()

        if not from_node or not to_node:
            messagebox.showwarning("Input Error", "Please enter both node IDs!")
            return

        if from_node not in self.nodes:
            messagebox.showwarning("Node Not Found", f"Node '{from_node}' does not exist!")
            return

        if to_node not in self.nodes:
            messagebox.showwarning("Node Not Found", f"Node '{to_node}' does not exist!")
            return

        # Add edge (undirected graph)
        edge = tuple(sorted([from_node, to_node]))
        if edge in self.edges:
            messagebox.showwarning("Duplicate Edge", "Edge already exists!")
            return

        self.edges.add(edge)
        self.from_entry.delete(0, 'end')
        self.to_entry.delete(0, 'end')
        self.draw_graph()

    def clear_graph(self):
        """Clear all nodes and edges from the graph."""
        self.nodes.clear()
        self.edges.clear()
        self.selected_nodes.clear()
        self.draw_graph()

    def on_canvas_click(self, event):
        """Handle canvas click for interactive node placement."""
        # Check if user clicked on existing node
        for node_id, (x, y) in self.nodes.items():
            distance = math.sqrt((event.x - x) ** 2 + (event.y - y) ** 2)
            if distance <= self.node_radius:
                messagebox.showinfo("Node Info", f"Clicked on node: {node_id}")
                return

        # If clicked on empty space and there's text in node entry, place node there
        node_id = self.node_entry.get().strip()
        if node_id and node_id not in self.nodes:
            self.nodes[node_id] = (event.x, event.y)
            self.node_entry.delete(0, 'end')
            self.draw_graph()

    def draw_graph(self):
        """Draw the current state of the graph on the canvas."""
        self.canvas.delete("all")

        if not self.nodes:
            # Show empty graph message
            self.canvas.create_text(400, 200,
                                    text="Graph is empty\n\nAdd nodes or click on canvas after entering node ID",
                                    font=('Arial', 14), fill='gray', justify='center')
            return

        # Draw edges first (so they appear behind nodes)
        for edge in self.edges:
            node1, node2 = edge
            x1, y1 = self.nodes[node1]
            x2, y2 = self.nodes[node2]

            self.canvas.create_line(x1, y1, x2, y2, width=2, fill='gray')

        # Draw nodes
        for node_id, (x, y) in self.nodes.items():
            # Draw circle
            self.canvas.create_oval(x - self.node_radius, y - self.node_radius,
                                    x + self.node_radius, y + self.node_radius,
                                    fill='lightblue', outline='black', width=2)

            # Draw node label
            self.canvas.create_text(x, y, text=str(node_id), font=('Arial', 10, 'bold'))

        # Draw instructions
        self.canvas.create_text(400, 20,
                                text="Click on canvas after entering node ID to place nodes interactively",
                                font=('Arial', 10), fill='blue')


def main():
    """Main function to run the Data Structures Visualizer application."""
    root = tk.Tk()
    app = DataStructureVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()