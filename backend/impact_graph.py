import matplotlib.pyplot as plt
import numpy as np

# Ghost-Asset Brand Colors
COLOR_BG = "#0B1220"
COLOR_CO2 = "#2563EB"       # Electric Blue
COLOR_WASTE = "#22C55E"     # Neon Green
COLOR_TEXT = "#F8FAFC"
COLOR_GRID = "rgba(255, 255, 255, 0.05)"

# Dataset from ImpactAnalyticsPage
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
co2_data = [120, 180, 320, 280, 450, 520]
waste_data = [450, 520, 850, 710, 1100, 1300]

def generate_impact_graph():
    # Setup Figure with Dark Theme (Matching Ghost-Asset)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 7))
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)

    # Plot Standard Lines (Matching User's Request)
    ax.plot(months, co2_data, color="#3b82f6", linewidth=4, label='CO2_REDUCTION', marker='o', markersize=8, markerfacecolor='white', markeredgewidth=2)
    ax.plot(months, waste_data, color="#f97316", linewidth=4, label='WASTE_MITIGATION', marker='o', markersize=8, markerfacecolor='white', markeredgewidth=2)

    # Aesthetic Tuning
    ax.set_title("IMPACT FLUX TRAJECTORY", loc='left', pad=30, fontsize=18, fontweight='black', color=COLOR_TEXT)
    ax.text(0, 1.05, "PERSISTENT MONITORING OF CIRCULAR EFFICIENCY GAINS.", transform=ax.transAxes, fontsize=9, fontweight='bold', color=COLOR_TEXT, alpha=0.4, fontstyle='italic')

    # Legend Customization
    legend = ax.legend(loc='upper right', frameon=False, fontsize=9, ncol=2)
    for text in legend.get_texts():
        text.set_color(COLOR_TEXT)
        text.set_fontweight('black')

    # Grid & Axis Customization
    ax.grid(True, axis='y', linestyle='--', alpha=0.1, color='white')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_alpha(0.1)

    ax.tick_params(axis='both', which='major', labelsize=10, colors="#475569")
    for tick in ax.get_xticklabels():
        tick.set_fontweight('black')

    # Set Y limits to match the UI labels (0, 350, 700, 1050, 1400)
    ax.set_yticks([0, 350, 700, 1050, 1400])
    ax.set_ylim(0, 1500)

    # Save and Show results
    plt.tight_layout()
    output_path = "impact_trajectory.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Graph generated successfully: {output_path}")

if __name__ == "__main__":
    try:
        generate_impact_graph()
    except Exception as e:
        print(f"Error generating graph: {e}")
