import pandas as pd
import numpy as np

class ColorDetector:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.colors_df = self._load_colors()

    def _load_colors(self):
        """Loads the color database from CSV."""
        try:
            # The CSV has headers: color_name, hex, r, g, b
            df = pd.read_csv(self.csv_path)
            return df
        except Exception as e:
            print(f"Error loading colors CSV: {e}")
            return None

    def get_color_name(self, r, g, b):
        """Finds the nearest color name from RGB values using Euclidean distance."""
        if self.colors_df is None:
            return "Unknown", "#000000"

        # Calculate distance for all colors in the database
        # Distance = sqrt((r-r1)^2 + (g-g1)^2 + (b-b1)^2)
        # We can use the squared distance to avoid sqrt for performance
        dist = (
            (self.colors_df['r'] - r)**2 + 
            (self.colors_df['g'] - g)**2 + 
            (self.colors_df['b'] - b)**2
        )
        
        # Get the index of the minimum distance
        min_idx = dist.idxmin()
        
        color_name = self.colors_df.loc[min_idx, 'color_name']
        hex_value = self.colors_df.loc[min_idx, 'hex']
        
        return color_name, hex_value

    @staticmethod
    def rgb_to_hex(r, g, b):
        """Converts RGB to HEX string."""
        return '#{:02x}{:02x}{:02x}'.format(r, g, b).upper()
