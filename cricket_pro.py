import tkinter as tk
from tkinter import ttk

def calculate_projection():
    """Calculates the projected score based on current match conditions."""
    try:
        # Grab the current match stats from the UI fields
        runs = int(runs_var.get())
        wickets = int(wickets_var.get())
        overs = float(overs_var.get())
        venue = venue_var.get()
        has_star_player = star_var.get()

        # We can't predict anything if the match hasn't actually started
        if overs <= 0: 
            return
        
        # 1. The Basics: How are they playing right now?
        current_run_rate = runs / overs
        overs_left = 20 - overs
        
        # 2. Ground Reality: Different pitches behave differently
        # Chinnaswamy is a batting paradise, Chepauk is notoriously slow.
        venue_boosts = {
            "Chinnaswamy (High)": 1.3, 
            "Wankhede (Flat)": 1.15, 
            "Chepauk (Spin)": 0.85, 
            "Normal": 1.0

        }
        pitch_factor = venue_boosts.get(venue, 1.0)
        
        # 3. The 'Kohli' Effect: Set batsmen usually accelerate in the death overs
        star_factor = 1.25 if has_star_player else 1.0
        
        # 4. Scoreboard Pressure: Losing wickets naturally slows down the run rate
        wicket_pressure = 1 - (wickets * 0.07)

        # Let's put it all together for the final projection
        expected_runs = runs + (current_run_rate * overs_left * wicket_pressure * pitch_factor * star_factor)
        
        # Quick and dirty win probability based on momentum
        win_prob = (current_run_rate * 7.5) + ((10 - wickets) * 2.5)
        win_prob = min(99, max(1, win_prob)) # Keep it bounded between 1 and 99%

        # Update the screen with our results
        res_label.config(text=f"PROJECTED: {int(expected_runs)}")
        crr_label.config(text=f"Current RR: {current_run_rate:.2f}")
        
        # Change color based on who's winning (Green for good, Red for trouble)
        if win_prob > 50:
            prob_label.config(text=f"Win Probability: {int(win_prob)}%", fg="#2ecc71") 
        else:
            prob_label.config(text=f"Win Probability: {int(win_prob)}%", fg="#e74c3c")

    except ValueError:
        # If the user types "hello" instead of a number, catch it gracefully
        res_label.config(text="Please enter valid numbers!", fg="red")


# --- Let's build the actual App Window ---
window = tk.Tk()
window.title("Cricket Pro Analytics")
window.geometry("380x580")
window.configure(bg="#121212") # Dark mode because it looks cleaner

# Main Title
tk.Label(window, text="CRICKET ANYLYSIS", font=("Arial", 22, "bold"), bg="#121212", fg="#dfcfcf").pack(pady=25)

# We'll put all inputs inside this frame to keep the layout tidy
input_frame = tk.Frame(window, bg="#121212")
input_frame.pack(padx=30, fill="x")

# Helper function so we don't repeat the same UI code 3 times
def create_input_field(label_text, variable):
    tk.Label(input_frame, text=label_text, bg="#121212", fg="#aaaaaa", font=("Arial", 10)).pack(anchor="w")
    entry_box = tk.Entry(input_frame, textvariable=variable, font=("Arial", 14), bg="#1e1e1e", fg="white", borderwidth=0)
    entry_box.pack(fill="x", pady=(0, 15), ipady=8)

# Store our input data here (with some default values)
runs_var = tk.StringVar(value="140")
wickets_var = tk.StringVar(value="3")
overs_var = tk.StringVar(value="15.0")

# Draw the text boxes on the screen
create_input_field("Current Runs", runs_var)
create_input_field("Wickets Lost", wickets_var)
create_input_field("Overs Done (e.g. 14.2)", overs_var)

# Dropdown menu for the ground
tk.Label(input_frame, text="Match Venue", bg="#121212", fg="#aaaaaa", font=("Arial", 10)).pack(anchor="w")
venue_var = tk.StringVar(value="Normal")
venue_dropdown = ttk.Combobox(input_frame, textvariable=venue_var, values=["Normal", "Chinnaswamy (High)", "Wankhede (Flat)", "Chepauk (Spin)"])
venue_dropdown.pack(fill="x", pady=(0, 15))

# The Star Player checkbox
star_var = tk.BooleanVar()
tk.Checkbutton(input_frame, text="Star Batsman at Crease?", variable=star_var, bg="#121212", fg="#e8d896", selectcolor="#121212", font=("Arial", 11, "bold")).pack(pady=10)

# The primary action button
analyze_btn = tk.Button(window, text="ANALYZE MATCH", command=calculate_projection, bg="#ff4b4b", fg="Black", font=("Arial", 12, "bold"), borderwidth=0, cursor="hand2", highlightthickness=0)
analyze_btn.pack(pady=20, padx=30, fill="x", ipady=10)

# Where we show the final calculated numbers
res_label = tk.Label(window, text="PROJECTED: ---", font=("Arial", 22, "bold"), bg="#121212", fg="#ff4b4b")
res_label.pack()

crr_label = tk.Label(window, text="Current RR: 0.00", font=("Arial", 10), bg="#121212", fg="#666666")
crr_label.pack()

prob_label = tk.Label(window, text="Win Probability: --%", font=("Arial", 15, "bold"), bg="#121212", fg="white")
prob_label.pack(pady=15)

# Start the application loop (Standard Python practice)
if __name__ == "__main__":
    window.mainloop()
