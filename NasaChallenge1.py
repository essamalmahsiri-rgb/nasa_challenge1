#!/usr/bin/env python3
"""
🌍 ENHANCED METEOR IMPACT SIMULATOR 🌠
Professional-grade meteor impact simulation with advanced visual effects
Python 3.13 Compatible - No external dependencies required
"""

import tkinter as tk
from tkinter import ttk
import math
import random
import time
import threading
import sys

class EnhancedMeteorSimulator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🌍 ENHANCED METEOR IMPACT SIMULATOR 🌠")
        self.root.geometry("1600x1000")
        self.root.configure(bg='#0a0a0a')
        self.root.resizable(True, True)
       
        # Enhanced styling
        self.setup_styles()
       
        # Simulation variables
        self.meteor_x = 100
        self.meteor_y = 100
        self.meteor_vx = 2
        self.meteor_vy = 2
        self.earth_x = 700
        self.earth_y = 450
        self.earth_radius = 90
        self.meteor_radius = 20
        self.simulation_running = False
        self.impact_occurred = False
        self.impact_zone_radius = 0
        self.impact_zone_max_radius = 200
        self.impact_animation_frame = 0
       
        # Meteor properties
        self.meteor_size = tk.DoubleVar(value=50.0)
        self.meteor_speed = tk.DoubleVar(value=8.0)
        self.meteor_density = tk.DoubleVar(value=3000.0)
        self.meteor_angle = tk.DoubleVar(value=45.0)
        self.meteor_material = tk.StringVar(value="Iron")
       
        # Earth properties
        self.earth_atmosphere = tk.DoubleVar(value=100.0)
        self.earth_gravity = tk.DoubleVar(value=9.8)
       
        # Animation variables
        self.particles = []
        self.explosion_particles = []
        self.trail_points = []
        self.shockwave_rings = []
       
        self.setup_ui()
        self.create_canvas()
        self.start_animation_loop()
       
    def setup_styles(self):
        # Configure ttk styles for professional look
        style = ttk.Style()
        style.theme_use('clam')
       
        # Configure combobox style
        style.configure('Professional.TCombobox',
                       fieldbackground='#2a2a2a',
                       background='#2a2a2a',
                       foreground='white',
                       bordercolor='#444444',
                       lightcolor='#666666',
                       darkcolor='#111111')
       
        # Configure scrollbar style
        style.configure('Professional.Vertical.TScrollbar',
                       background='#2a2a2a',
                       troughcolor='#1a1a1a',
                       bordercolor='#444444',
                       arrowcolor='#ffffff',
                       darkcolor='#333333',
                       lightcolor='#555555')
       
    def setup_ui(self):
        # Main container with gradient effect
        main_frame = tk.Frame(self.root, bg='#0a0a0a')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
       
        # Control panel with enhanced styling
        self.control_frame = tk.Frame(main_frame, bg='#1a1a2e', relief=tk.RAISED, bd=3)
        self.control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
       
        # Canvas frame with border
        canvas_frame = tk.Frame(main_frame, bg='#0f0f23', relief=tk.RAISED, bd=3)
        canvas_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
       
        # Enhanced title with gradient effect
        title_frame = tk.Frame(self.control_frame, bg='#1a1a2e')
        title_frame.pack(fill=tk.X, pady=15)
       
        title_label = tk.Label(title_frame, text="🌍 METEOR IMPACT",
                              font=('Arial Black', 18, 'bold'), fg='#00ff88', bg='#1a1a2e')
        title_label.pack()
       
        subtitle_label = tk.Label(title_frame, text="PROFESSIONAL SIMULATOR",
                                 font=('Arial', 12, 'bold'), fg='#ff6600', bg='#1a1a2e')
        subtitle_label.pack()
       
        # Status indicator
        self.status_frame = tk.Frame(title_frame, bg='#1a1a2e')
        self.status_frame.pack(fill=tk.X, pady=5)
       
        self.status_label = tk.Label(self.status_frame, text="● READY",
                                    font=('Arial', 10, 'bold'), fg='#00ff00', bg='#1a1a2e')
        self.status_label.pack()
       
        # Scrollable frame for controls with enhanced styling
        canvas_scroll = tk.Canvas(self.control_frame, bg='#1a1a2e', width=400, height=750,
                                 highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.control_frame, orient="vertical", command=canvas_scroll.yview,
                                 style='Professional.Vertical.TScrollbar')
        scrollable_frame = tk.Frame(canvas_scroll, bg='#1a1a2e')
       
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas_scroll.configure(scrollregion=canvas_scroll.bbox("all"))
        )
       
        canvas_scroll.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas_scroll.configure(yscrollcommand=scrollbar.set)
       
        canvas_scroll.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
       
        # Enhanced Meteor Controls
        meteor_frame = tk.LabelFrame(scrollable_frame, text="🌠 METEOR SPECIFICATIONS",
                                   font=('Arial Black', 14, 'bold'), fg='#ff6600', bg='#1a1a2e',
                                   relief=tk.RAISED, bd=2)
        meteor_frame.pack(fill=tk.X, padx=15, pady=10)
       
        # Enhanced sliders with value displays
        self.create_enhanced_slider(meteor_frame, "Diameter (meters)", self.meteor_size, 10, 300, "🪨", "#ff6600")
        self.create_enhanced_slider(meteor_frame, "Velocity (km/s)", self.meteor_speed, 1, 70, "⚡", "#ffaa00")
        self.create_enhanced_slider(meteor_frame, "Density (kg/m³)", self.meteor_density, 1000, 10000, "⚖️", "#ff8800")
        self.create_enhanced_slider(meteor_frame, "Impact Angle (°)", self.meteor_angle, 15, 90, "📐", "#ff4400")
       
        # Enhanced Material Selection
        material_subframe = tk.Frame(meteor_frame, bg='#1a1a2e')
        material_subframe.pack(fill=tk.X, padx=10, pady=8)
       
        tk.Label(material_subframe, text="🧪 Material Composition:", font=('Arial', 12, 'bold'),
                fg='#ffffff', bg='#1a1a2e').pack(anchor='w')
       
        material_combo = ttk.Combobox(material_subframe, textvariable=self.meteor_material,
                                     values=["Iron", "Stone", "Ice", "Nickel-Iron", "Carbonaceous", "Silicate", "Metallic"],
                                     style='Professional.TCombobox', font=('Arial', 11), state="readonly")
        material_combo.pack(fill=tk.X, pady=5)
       
        # Enhanced Earth Controls
        earth_frame = tk.LabelFrame(scrollable_frame, text="🌍 PLANETARY PARAMETERS",
                                  font=('Arial Black', 14, 'bold'), fg='#0088ff', bg='#1a1a2e',
                                  relief=tk.RAISED, bd=2)
        earth_frame.pack(fill=tk.X, padx=15, pady=10)
       
        self.create_enhanced_slider(earth_frame, "Atmosphere Density (km)", self.earth_atmosphere, 30, 250, "🌫️", "#0088ff")
        self.create_enhanced_slider(earth_frame, "Gravitational Force (m/s²)", self.earth_gravity, 3.0, 20.0, "🌍", "#0066cc", resolution=0.1)
       
        # Enhanced Control Buttons
        button_frame = tk.Frame(scrollable_frame, bg='#1a1a2e')
        button_frame.pack(fill=tk.X, padx=15, pady=25)
       
        # Start/Pause Button with enhanced styling
        self.sim_button = tk.Button(button_frame, text="🚀 LAUNCH SIMULATION",
                                   command=self.start_simulation, font=('Arial Black', 14, 'bold'),
                                   bg='#00ff44', fg='#000000', relief=tk.RAISED, bd=4,
                                   activebackground='#00cc33', activeforeground='#000000',
                                   cursor='hand2')
        self.sim_button.pack(fill=tk.X, pady=6)
       
        # Reset Button
        reset_button = tk.Button(button_frame, text="🔄 SYSTEM RESET",
                               command=self.reset_simulation, font=('Arial Black', 12, 'bold'),
                               bg='#ffaa00', fg='#000000', relief=tk.RAISED, bd=4,
                               activebackground='#ff8800', activeforeground='#000000',
                               cursor='hand2')
        reset_button.pack(fill=tk.X, pady=6)
       
        # Random Scenario Button
        random_button = tk.Button(button_frame, text="🎲 RANDOM SCENARIO",
                                command=self.random_scenario, font=('Arial Black', 12, 'bold'),
                                bg='#ff00aa', fg='#ffffff', relief=tk.RAISED, bd=4,
                                activebackground='#cc0088', activeforeground='#ffffff',
                                cursor='hand2')
        random_button.pack(fill=tk.X, pady=6)
       
        # Enhanced Impact Report with professional styling
        report_frame = tk.LabelFrame(scrollable_frame, text="📊 IMPACT ANALYSIS REPORT",
                                   font=('Arial Black', 14, 'bold'), fg='#ffff00', bg='#1a1a2e',
                                   relief=tk.RAISED, bd=2)
        report_frame.pack(fill=tk.X, padx=15, pady=10)
       
        # Report text with enhanced styling
        self.report_text = tk.Text(report_frame, height=12, width=45, font=('Consolas', 10),
                                  bg='#000000', fg='#00ff00', insertbackground='#00ff00',
                                  relief=tk.SUNKEN, bd=2, wrap=tk.WORD)
        self.report_text.pack(fill=tk.BOTH, padx=8, pady=8)
       
        # Enhanced Canvas for simulation
        self.canvas = tk.Canvas(canvas_frame, bg='#000011', width=1000, height=800,
                               relief=tk.SUNKEN, bd=3, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
       
    def create_enhanced_slider(self, parent, label, variable, min_val, max_val, emoji, color, resolution=1):
        frame = tk.Frame(parent, bg='#1a1a2e')
        frame.pack(fill=tk.X, padx=10, pady=8)
       
        # Label with emoji and enhanced styling
        label_frame = tk.Frame(frame, bg='#1a1a2e')
        label_frame.pack(fill=tk.X)
       
        tk.Label(label_frame, text=f"{emoji} {label}:", font=('Arial', 11, 'bold'),
                fg='#ffffff', bg='#1a1a2e').pack(side=tk.LEFT)
       
        # Value display
        value_label = tk.Label(label_frame, textvariable=variable,
                             bg='#2a2a2a', fg=color, font=('Arial', 10, 'bold'),
                             relief=tk.SUNKEN, bd=1, width=8)
        value_label.pack(side=tk.RIGHT)
       
        # Enhanced slider
        slider = tk.Scale(frame, from_=min_val, to=max_val, orient=tk.HORIZONTAL,
                         variable=variable, bg='#2a2a2a', fg='#ffffff',
                         highlightbackground='#1a1a2e', troughcolor=color,
                         activebackground=color, resolution=resolution,
                         font=('Arial', 9), relief=tk.RAISED, bd=2)
        slider.pack(fill=tk.X, pady=3)
       
    def create_canvas(self):
        # Enhanced starfield with different star sizes
        for _ in range(200):
            x = random.randint(0, 1000)
            y = random.randint(0, 800)
            size = random.choice([1, 2, 3])
            brightness = random.choice(['#ffffff', '#ccccff', '#ffffcc', '#ffcccc'])
            self.canvas.create_oval(x, y, x+size, y+size, fill=brightness, outline=brightness)
       
        # Enhanced Earth with detailed surface
        self.earth_id = self.canvas.create_oval(
            self.earth_x - self.earth_radius, self.earth_y - self.earth_radius,
            self.earth_x + self.earth_radius, self.earth_y + self.earth_radius,
            fill='#0066cc', outline='#004499', width=4
        )
       
        # Earth continents with enhanced detail
        continent_coords = [
            (self.earth_x - 60, self.earth_y - 50, self.earth_x + 20, self.earth_y + 10),
            (self.earth_x + 10, self.earth_y - 70, self.earth_x + 70, self.earth_y - 20),
            (self.earth_x - 40, self.earth_y + 20, self.earth_x + 30, self.earth_y + 60)
        ]
       
        for coords in continent_coords:
            self.canvas.create_oval(*coords, fill='#228844', outline='#116622', width=1)
       
        # Enhanced atmosphere with gradient effect
        for i in range(5):
            radius = self.earth_radius + 15 + i * 8
            alpha = 1 - (i * 0.15)
            color_intensity = int(102 * alpha)
            color = f"#{color_intensity:02x}{color_intensity+50:02x}ff"
           
            self.atmosphere_id = self.canvas.create_oval(
                self.earth_x - radius, self.earth_y - radius,
                self.earth_x + radius, self.earth_y + radius,
                fill='', outline=color, width=2
            )
       
        # Enhanced meteor
        self.meteor_id = self.canvas.create_oval(
            self.meteor_x - self.meteor_radius, self.meteor_y - self.meteor_radius,
            self.meteor_x + self.meteor_radius, self.meteor_y + self.meteor_radius,
            fill='#ff6600', outline='#ff3300', width=3
        )
       
        # Add meteor glow effect
        self.meteor_glow_id = self.canvas.create_oval(
            self.meteor_x - self.meteor_radius - 5, self.meteor_y - self.meteor_radius - 5,
            self.meteor_x + self.meteor_radius + 5, self.meteor_y + self.meteor_radius + 5,
            fill='', outline='#ff9900', width=2
        )
       
    def start_simulation(self):
        if not self.simulation_running:
            self.simulation_running = True
            self.impact_occurred = False
            self.impact_zone_radius = 0
            self.impact_animation_frame = 0
            self.sim_button.config(text="⏸️ PAUSE SIMULATION", bg='#ff6600')
            self.status_label.config(text="● SIMULATION ACTIVE", fg='#ff6600')
            self.reset_meteor_position()
            self.calculate_trajectory()
            self.update_report("🚀 SIMULATION INITIATED\n\nMeteor trajectory calculated...\nApproaching Earth's atmosphere...")
        else:
            self.simulation_running = False
            self.sim_button.config(text="🚀 LAUNCH SIMULATION", bg='#00ff44')
            self.status_label.config(text="● PAUSED", fg='#ffaa00')
   
    def reset_simulation(self):
        self.simulation_running = False
        self.impact_occurred = False
        self.impact_zone_radius = 0
        self.impact_animation_frame = 0
        self.sim_button.config(text="🚀 LAUNCH SIMULATION", bg='#00ff44')
        self.status_label.config(text="● READY", fg='#00ff00')
        self.reset_meteor_position()
        self.particles.clear()
        self.explosion_particles.clear()
        self.trail_points.clear()
        self.shockwave_rings.clear()
        self.canvas.delete("particle")
        self.canvas.delete("explosion")
        self.canvas.delete("trail")
        self.canvas.delete("impact_zone")
        self.canvas.delete("shockwave")
        self.update_report("🔄 SYSTEM RESET COMPLETE\n\nAll parameters restored to default.\nReady for new simulation.")
       
    def random_scenario(self):
        self.meteor_size.set(random.randint(25, 200))
        self.meteor_speed.set(random.randint(8, 50))
        self.meteor_density.set(random.randint(2000, 8000))
        self.meteor_angle.set(random.randint(25, 85))
        materials = ["Iron", "Stone", "Ice", "Nickel-Iron", "Carbonaceous", "Silicate", "Metallic"]
        self.meteor_material.set(random.choice(materials))
        self.earth_atmosphere.set(random.randint(80, 180))
        self.earth_gravity.set(round(random.uniform(5.0, 15.0), 1))
        self.update_report("🎲 RANDOM SCENARIO GENERATED\n\nParameters randomized for maximum chaos!\nClick LAUNCH to begin destruction!")
       
    def reset_meteor_position(self):
        angle_rad = math.radians(self.meteor_angle.get())
        distance = 400
       
        self.meteor_x = self.earth_x - distance * math.cos(angle_rad)
        self.meteor_y = self.earth_y - distance * math.sin(angle_rad)
       
        self.meteor_radius = max(8, int(self.meteor_size.get() / 6))
       
        # Update meteor position
        self.canvas.coords(self.meteor_id,
                          self.meteor_x - self.meteor_radius,
                          self.meteor_y - self.meteor_radius,
                          self.meteor_x + self.meteor_radius,
                          self.meteor_y + self.meteor_radius)
       
        # Update meteor glow
        self.canvas.coords(self.meteor_glow_id,
                          self.meteor_x - self.meteor_radius - 8,
                          self.meteor_y - self.meteor_radius - 8,
                          self.meteor_x + self.meteor_radius + 8,
                          self.meteor_y + self.meteor_radius + 8)
       
        # Update meteor color based on material
        colors = {
            "Iron": "#888888",
            "Stone": "#aa6644",
            "Ice": "#aaccff",
            "Nickel-Iron": "#666699",
            "Carbonaceous": "#333333",
            "Silicate": "#bb8866",
            "Metallic": "#cccccc"
        }
        color = colors.get(self.meteor_material.get(), "#ff6600")
        self.canvas.itemconfig(self.meteor_id, fill=color)
       
    def calculate_trajectory(self):
        angle_rad = math.radians(self.meteor_angle.get())
        speed = self.meteor_speed.get() * 0.6  # Scale for smooth animation
       
        self.meteor_vx = speed * math.cos(angle_rad)
        self.meteor_vy = speed * math.sin(angle_rad)
       
    def update_simulation(self):
        if not self.simulation_running or self.impact_occurred:
            return
           
        # Update meteor position
        self.meteor_x += self.meteor_vx
        self.meteor_y += self.meteor_vy
       
        # Add gravity effect as meteor approaches Earth
        distance_to_earth = math.sqrt((self.meteor_x - self.earth_x)**2 +
                                    (self.meteor_y - self.earth_y)**2)
       
        if distance_to_earth < 300:
            gravity_factor = self.earth_gravity.get() / max(distance_to_earth, 1) * 0.03
            direction_x = (self.earth_x - self.meteor_x) / max(distance_to_earth, 1)
            direction_y = (self.earth_y - self.meteor_y) / max(distance_to_earth, 1)
           
            self.meteor_vx += direction_x * gravity_factor
            self.meteor_vy += direction_y * gravity_factor
       
        # Update meteor visual
        self.canvas.coords(self.meteor_id,
                          self.meteor_x - self.meteor_radius,
                          self.meteor_y - self.meteor_radius,
                          self.meteor_x + self.meteor_radius,
                          self.meteor_y + self.meteor_radius)
       
        # Update meteor glow
        self.canvas.coords(self.meteor_glow_id,
                          self.meteor_x - self.meteor_radius - 8,
                          self.meteor_y - self.meteor_radius - 8,
                          self.meteor_x + self.meteor_radius + 8,
                          self.meteor_y + self.meteor_radius + 8)
       
        # Enhanced trail effect
        self.trail_points.append((self.meteor_x, self.meteor_y))
        if len(self.trail_points) > 30:
            self.trail_points.pop(0)
           
        self.canvas.delete("trail")
        for i, (x, y) in enumerate(self.trail_points):
            alpha = i / len(self.trail_points)
            size = int(alpha * 8)
            if size > 0:
                red = int(255 * alpha)
                green = int(150 * alpha)
                blue = int(50 * alpha)
                color = f"#{red:02x}{green:02x}{blue:02x}"
                self.canvas.create_oval(x-size, y-size, x+size, y+size,
                                      fill=color, outline="", tags="trail")
       
        # Check for impact
        if distance_to_earth <= self.earth_radius + self.meteor_radius:
            self.handle_impact()
           
        # Check if meteor is off screen
        if (self.meteor_x < -100 or self.meteor_x > 1100 or
            self.meteor_y < -100 or self.meteor_y > 900):
            self.simulation_running = False
            self.sim_button.config(text="🚀 LAUNCH SIMULATION", bg='#00ff44')
            self.status_label.config(text="● MISS", fg='#ffaa00')
            self.update_report("❌ TRAJECTORY MISS\n\nMeteor failed to impact Earth.\nAdjust angle and try again!")
           
    def handle_impact(self):
        self.impact_occurred = True
        self.simulation_running = False
        self.sim_button.config(text="🚀 LAUNCH SIMULATION", bg='#00ff44')
        self.status_label.config(text="● IMPACT DETECTED", fg='#ff0000')
       
        # Calculate impact zone size based on meteor properties
        mass = self.calculate_meteor_mass()
        velocity = self.meteor_speed.get()
        self.impact_zone_max_radius = min(300, int(math.sqrt(mass * velocity) / 1000))
       
        # Create enhanced explosion effect
        for _ in range(80):
            particle_x = self.earth_x + random.randint(-150, 150)
            particle_y = self.earth_y + random.randint(-150, 150)
            particle_vx = random.randint(-15, 15)
            particle_vy = random.randint(-15, 15)
           
            particle = self.canvas.create_oval(
                particle_x-5, particle_y-5, particle_x+5, particle_y+5,
                fill=random.choice(['#ff0000', '#ff6600', '#ffff00', '#ffffff', '#ff3300', '#ffaa00']),
                outline="", tags="explosion"
            )
           
            self.explosion_particles.append({
                'id': particle,
                'x': particle_x,
                'y': particle_y,
                'vx': particle_vx,
                'vy': particle_vy,
                'life': 150
            })
       
        # Create shockwave rings
        for i in range(5):
            self.shockwave_rings.append({
                'radius': 0,
                'max_radius': 100 + i * 50,
                'life': 200 - i * 20,
                'color_intensity': 255 - i * 40
            })
       
        # Calculate and display impact results
        self.calculate_impact_damage()
       
    def animate_impact_zone(self):
        if self.impact_occurred and self.impact_animation_frame < 100:
            self.impact_animation_frame += 2
           
            # Animate growing red impact zone
            if self.impact_zone_radius < self.impact_zone_max_radius:
                self.impact_zone_radius += self.impact_zone_max_radius / 50
               
                # Create pulsing red impact zone
                pulse = math.sin(self.impact_animation_frame * 0.2) * 0.3 + 0.7
                red_intensity = int(255 * pulse)
                color = f"#{red_intensity:02x}0000"
               
                self.canvas.delete("impact_zone")
                self.canvas.create_oval(
                    self.earth_x - self.impact_zone_radius,
                    self.earth_y - self.impact_zone_radius,
                    self.earth_x + self.impact_zone_radius,
                    self.earth_y + self.impact_zone_radius,
                    fill=color, outline='#ff0000', width=3, tags="impact_zone"
                )
               
                # Add multiple impact rings
                for i in range(3):
                    ring_radius = self.impact_zone_radius + i * 20
                    ring_alpha = 1 - (i * 0.3)
                    ring_color = f"#{int(255*ring_alpha):02x}0000"
                    self.canvas.create_oval(
                        self.earth_x - ring_radius,
                        self.earth_y - ring_radius,
                        self.earth_x + ring_radius,
                        self.earth_y + ring_radius,
                        fill='', outline=ring_color, width=2, tags="impact_zone"
                    )
       
        # Animate shockwave rings
        rings_to_remove = []
        for ring in self.shockwave_rings:
            ring['radius'] += 8
            ring['life'] -= 3
           
            if ring['life'] <= 0 or ring['radius'] > ring['max_radius']:
                rings_to_remove.append(ring)
            else:
                alpha = ring['life'] / 200
                color_intensity = int(ring['color_intensity'] * alpha)
                color = f"#{color_intensity:02x}{color_intensity//2:02x}00"
               
                self.canvas.delete("shockwave")
                self.canvas.create_oval(
                    self.earth_x - ring['radius'],
                    self.earth_y - ring['radius'],
                    self.earth_x + ring['radius'],
                    self.earth_y + ring['radius'],
                    fill='', outline=color, width=4, tags="shockwave"
                )
       
        for ring in rings_to_remove:
            self.shockwave_rings.remove(ring)
           
    def calculate_impact_damage(self):
        # Enhanced damage calculations
        mass = self.calculate_meteor_mass()
        velocity = self.meteor_speed.get() * 1000  # Convert to m/s
        kinetic_energy = 0.5 * mass * velocity**2
       
        # Convert to TNT equivalent
        tnt_equivalent = kinetic_energy / (4.184e9)
       
        # Enhanced crater size calculation
        crater_diameter = (kinetic_energy / 1e15) ** 0.25 * 1200  # meters
        crater_depth = crater_diameter * 0.3
       
        # Determine damage classification
        if tnt_equivalent < 1000:
            damage_level = "MINIMAL IMPACT"
            damage_class = "Class I"
            damage_emoji = "🟢"
            threat_level = "LOW"
        elif tnt_equivalent < 100000:
            damage_level = "MODERATE DESTRUCTION"
            damage_class = "Class II"
            damage_emoji = "🟡"
            threat_level = "MEDIUM"
        elif tnt_equivalent < 10000000:
            damage_level = "SEVERE DEVASTATION"
            damage_class = "Class III"
            damage_emoji = "🟠"
            threat_level = "HIGH"
        else:
            damage_level = "EXTINCTION EVENT"
            damage_class = "Class IV"
            damage_emoji = "🔴"
            threat_level = "CRITICAL"
       
        # Enhanced material effects
        material_effects = {
            "Iron": "Metallic contamination, magnetic anomalies",
            "Stone": "Silicate debris, dust cloud formation",
            "Ice": "Rapid sublimation, steam generation",
            "Nickel-Iron": "Heavy metal poisoning, deep penetration",
            "Carbonaceous": "Organic compound release, soot formation",
            "Silicate": "Glass formation, crystalline structures",
            "Metallic": "Electromagnetic interference, metal rain"
        }
       
        # Calculate additional effects
        seismic_magnitude = min(10, math.log10(max(tnt_equivalent/1000, 0.1)) + 3)
        fireball_radius = (tnt_equivalent**0.33 * 120)
        thermal_radius = (tnt_equivalent**0.33 * 600)
       
        # Enhanced report
        report = f"""💥 IMPACT ANALYSIS COMPLETE 💥
{'='*42}

🌠 PROJECTILE SPECIFICATIONS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Diameter: {self.meteor_size.get():.1f} meters
• Composition: {self.meteor_material.get()}
• Impact Velocity: {self.meteor_speed.get():.1f} km/s
• Total Mass: {mass:.2e} kg
• Material Density: {self.meteor_density.get():.0f} kg/m³
• Trajectory Angle: {self.meteor_angle.get():.1f}°

💥 IMPACT DYNAMICS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Kinetic Energy: {kinetic_energy:.2e} Joules
• TNT Equivalent: {tnt_equivalent:.2e} tons
• Impact Classification: {damage_class}
• Threat Level: {threat_level}

🌍 GEOLOGICAL EFFECTS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Crater Diameter: {crater_diameter:.0f} meters
• Crater Depth: {crater_depth:.0f} meters
• Seismic Magnitude: {seismic_magnitude:.1f}
• Material Effect: {material_effects.get(self.meteor_material.get(), 'Unknown')}

🔥 THERMAL & ATMOSPHERIC:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Fireball Radius: {fireball_radius:.0f} meters
• Thermal Burns: Up to {thermal_radius:.0f}m radius
• Atmospheric Disruption: Severe

{damage_emoji} DAMAGE ASSESSMENT:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{damage_level}

🎯 Ready for next simulation! 🎲
"""
       
        self.update_report(report)
       
    def calculate_meteor_mass(self):
        # Enhanced mass calculation with material density factors
        radius = self.meteor_size.get() / 2
        volume = (4/3) * math.pi * (radius**3)
       
        # Material density modifiers
        density_modifiers = {
            "Iron": 1.2,
            "Stone": 1.0,
            "Ice": 0.3,
            "Nickel-Iron": 1.5,
            "Carbonaceous": 0.7,
            "Silicate": 0.9,
            "Metallic": 1.8
        }
       
        modifier = density_modifiers.get(self.meteor_material.get(), 1.0)
        mass = volume * self.meteor_density.get() * modifier
        return mass
       
    def update_report(self, text):
        self.report_text.delete(1.0, tk.END)
        self.report_text.insert(tk.END, text)
       
    def animate_explosion(self):
        particles_to_remove = []
       
        for particle in self.explosion_particles:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += 0.2  # Gravity
            particle['vx'] *= 0.98  # Air resistance
            particle['life'] -= 2
           
            if particle['life'] <= 0:
                particles_to_remove.append(particle)
                self.canvas.delete(particle['id'])
            else:
                self.canvas.coords(particle['id'],
                                 particle['x']-4, particle['y']-4,
                                 particle['x']+4, particle['y']+4)
               
                # Enhanced color fading
                alpha = particle['life'] / 150
                if alpha > 0.8:
                    color = '#ffffff'
                elif alpha > 0.6:
                    color = '#ffff00'
                elif alpha > 0.4:
                    color = '#ff8800'
                elif alpha > 0.2:
                    color = '#ff0000'
                else:
                    color = '#660000'
                self.canvas.itemconfig(particle['id'], fill=color)
       
        for particle in particles_to_remove:
            self.explosion_particles.remove(particle)
           
    def start_animation_loop(self):
        def animation_loop():
            while True:
                try:
                    if self.simulation_running:
                        self.update_simulation()
                   
                    if self.explosion_particles:
                        self.animate_explosion()
                   
                    if self.impact_occurred:
                        self.animate_impact_zone()
                       
                    time.sleep(0.03)  # 33 FPS for ultra-smooth animation
                except:
                    break
               
        animation_thread = threading.Thread(target=animation_loop, daemon=True)
        animation_thread.start()
       
    def run(self):
        # Enhanced mouse wheel scrolling
        def on_mousewheel(event):
            try:
                if event.delta:
                    delta = int(-1 * (event.delta / 120))
                else:
                    delta = int(-1 * event.delta)
               
                widget = event.widget
                while widget and not hasattr(widget, 'yview_scroll'):
                    widget = widget.master
               
                if widget and hasattr(widget, 'yview_scroll'):
                    widget.yview_scroll(delta, "units")
            except:
                pass
       
        self.root.bind_all("<MouseWheel>", on_mousewheel)
        self.root.bind_all("<Button-4>", lambda e: on_mousewheel(type('', (), {'delta': 120})()))
        self.root.bind_all("<Button-5>", lambda e: on_mousewheel(type('', (), {'delta': -120})()))
       
        # Enhanced welcome message
        welcome_msg = """🌍 ENHANCED METEOR IMPACT SIMULATOR 🌠
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎮 PROFESSIONAL SIMULATION SYSTEM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 OPERATION INSTRUCTIONS:
• Adjust meteor specifications using sliders
• Select material composition from dropdown
• Configure planetary parameters
• Click 'LAUNCH SIMULATION' to begin

✨ ENHANCED FEATURES:
• Ultra-sharp professional interface
• Red impact zone visualization
• Advanced particle effects
• Real-time damage calculations
• Multi-layered explosion animations
• Shockwave propagation effects

🚀 QUICK START:
1. Click 'RANDOM SCENARIO' for instant setup
2. Hit 'LAUNCH SIMULATION' to witness destruction
3. Watch the RED IMPACT ZONE appear on contact!

⚡ System Status: READY FOR IMPACT ⚡"""
       
        self.update_report(welcome_msg)
       
        print("🌠 Enhanced Meteor Impact Simulator v2.0")
        print("✅ Professional interface loaded!")
        print("🎯 Red impact zone system active!")
        print("⚡ Ultra-sharp graphics enabled!")
       
        self.root.mainloop()

if __name__ == "__main__":
    try:
        print("🚀 Initializing Enhanced Meteor Impact Simulator...")
        simulator = EnhancedMeteorSimulator()
        simulator.run()
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to exit...")
