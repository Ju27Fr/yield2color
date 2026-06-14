import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
import numpy as np
import argparse


def generate_hex_colors(yields, lower_bound, upper_bound, colormap="viridis"):
    """
    Generate hex color codes for a list of yield values.

    Parameters:
    -----------
    yields : list or array
        Array of yield values to colorize
    lower_bound : float
        Minimum value for the color scale
    upper_bound : float
        Maximum value for the color scale
    colormap : str
        Name of the colormap to use (e.g., 'viridis', 'plasma', 'RdYlGn', 'Greens')

    Returns:
    --------
    list
        List of hex color codes corresponding to each yield value
    """

    # Create a normalizer to map yield values to [0, 1]
    norm = Normalize(vmin=lower_bound, vmax=upper_bound)

    # Get the colormap
    cmap = plt.get_cmap(colormap)

    # Generate hex colors for each yield
    hex_colors = []
    for yield_val in yields:
        # Normalize the yield value to [0, 1]
        normalized = norm(yield_val)
        # Get the RGBA color from the colormap
        rgba = cmap(normalized)
        # Convert RGBA to hex
        hex_color = "#{:02x}{:02x}{:02x}".format(
            int(rgba[0] * 255), int(rgba[1] * 255), int(rgba[2] * 255)
        )
        hex_colors.append(hex_color)

    return hex_colors


def comma_separated_ints(value, n=None):
    try:
        output = [int(x) for x in value.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid comma-separated integers: '{value}'")
    if n is not None and len(output) != n:
        raise argparse.ArgumentTypeError(
            f"Argument requires exactly {n} comma-separated integers. Got {len(output)}: '{value}'"
        )
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Yield2Color",
        description="Turn yield ranges into color codes.",
        usage="%(prog)s [options]",
        epilog="'Text at the bottom of the help.'",
    )
    parser.add_argument(
        "-b",
        "--bounds",
        type=lambda b: comma_separated_ints(b, n=2),
        help="Minimum and maximum",
        required=True,
    )
    parser.add_argument(
        "-c",
        "--cmap",
        type=str,
        default="RdYlGn",
        help="colormap to use, standard RdYlGn",
    )
    parser.add_argument(
        "-v",
        "--values",
        type=lambda b: comma_separated_ints(b),
        help="alternative to --bins/--bounds where users can specify the steps themselves. First value equates to min, last to max.",
        required=True,
    )
    args = parser.parse_args()

    # Define your parameters
    yields = args.values
    lower_bound = args.bounds[0]
    upper_bound = args.bounds[1]

    colormap_choice = args.cmap  # Change this to your preferred colormap

    # Generate colors
    hex_codes = generate_hex_colors(yields, lower_bound, upper_bound, colormap_choice)

    # Print results
    print("Hex Codes:")
    for yield_val, hex_code in zip(yields, hex_codes):
        print(f"  Yield {yield_val:6.1f} → {hex_code}")

    # Optional: Create a visualization
    print("\nGenerating visualization...")
    fig, ax = plt.subplots(figsize=(12, 3))

    for i, (yield_val, hex_code) in enumerate(zip(yields, hex_codes)):
        ax.add_patch(plt.Rectangle((i, 0), 1, 1, facecolor=hex_code))
        ax.text(
            i + 0.5,
            0.5,
            f"{yield_val}\n{hex_code}",
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            color="white",
        )

    ax.set_xlim(0, len(yields))
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(
        f"Yield Colors ({colormap_choice} colormap)", fontsize=14, fontweight="bold"
    )

    plt.tight_layout()
    plt.show()
