def recommend_outfit(skin_tone, occasion):

    # 🎨 COLOR COMBINATIONS WITH HEX
    color_map = {

        "Fair": [
            {"name": "Pastel Pink + White", "hex": ["#ffd1dc", "#ffffff"]},
            {"name": "Lavender + Sky Blue", "hex": ["#c8a2c8", "#87ceeb"]},
            {"name": "Mint Green + Beige", "hex": ["#98ff98", "#f5f5dc"]},
            {"name": "Peach + Silver", "hex": ["#ffcccb", "#c0c0c0"]}
        ],

        "Wheatish": [
            {"name": "Maroon + Teal", "hex": ["#800000", "#008080"]},
            {"name": "Navy Blue + Mustard", "hex": ["#000080", "#ffdb58"]},
            {"name": "Olive Green + Cream", "hex": ["#808000", "#fffdd0"]},
            {"name": "Rust Orange + Gold", "hex": ["#b7410e", "#ffd700"]}
        ],

        "Dusky": [
            {"name": "Emerald Green + Gold", "hex": ["#50c878", "#ffd700"]},
            {"name": "Deep Purple + Silver", "hex": ["#673147", "#c0c0c0"]},
            {"name": "Rust Orange + Cream", "hex": ["#b7410e", "#fffdd0"]},
            {"name": "Royal Blue + Beige", "hex": ["#4169e1", "#f5f5dc"]},
            {"name": "Mustard Yellow + Brown", "hex": ["#ffdb58", "#654321"]}
        ]
    }

    # 👗 OUTFIT IDEAS
    occasion_styles = {

        "College": [
            "Jeans + Cute Top",
            "Kurti + Leggings",
            "T-shirt + Denim Jacket",
            "Crop Top + Palazzo"
        ],

        "Festival": [
            "Anarkali Suit",
            "Silk Saree",
            "Lehenga",
            "Sharara Set"
        ],

        "Office": [
            "Formal Shirt + Trousers",
            "Kurti + Palazzo",
            "Blazer + Pants",
            "Pencil Skirt + Top"
        ],

        "Wedding": [
            "Designer Lehenga",
            "Heavy Saree",
            "Gown",
            "Anarkali with Dupatta"
        ]
    }

    # 📦 FINAL RESULT
    return {
        "styles": occasion_styles.get(occasion, ["Casual Outfit"]),
        "colors": color_map.get(skin_tone, [
            {"name": "Black + White", "hex": ["#000000", "#ffffff"]}
        ])
    }
