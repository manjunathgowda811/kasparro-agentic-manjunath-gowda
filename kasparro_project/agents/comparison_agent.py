class ComparisonAgent:
    """
    Responsibility:
    - Compare GlowBoost with a fictional product
    - Return structured comparison JSON
    """

    def build(self, product):
        product_b = {
            "name": "RadiantX Vitamin C Serum",
            "ingredients": ["Vitamin C"],
            "benefits": ["Glow enhancement"],
            "price": 899
        }

        return {
            "product_a": product["name"],
            "product_b": product_b["name"],
            "comparison": {
                "price": "GlowBoost is more affordable",
                "ingredients": "GlowBoost includes Hyaluronic Acid for hydration",
                "benefits": "Both products help with skin brightening"
            }
        }
