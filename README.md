Simple script that maps values between two bounds to a cmap and returns the hexcodes.


Usage:

python yield2color.py --values 20,40,50 --bounds 0,100 --cmap winter


Output:

Hex Codes:

Yield   20.0 → #0033e5

Yield   40.0 → #0066cc

Yield   50.0 → #0080bf


Generating visualization...


And it opens a matplot window visually showing the colors as a colorbar and the corresponding hexcodes as well.
