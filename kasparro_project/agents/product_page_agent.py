from templates.product_template import PRODUCT_TEMPLATE
from logic_blocks.benefits_block import benefits_block
from logic_blocks.ingredients_block import ingredients_block
from logic_blocks.price_block import price_block



class ProductPageAgent:
    """
    Responsibility:
    - Build product page JSON using product data
    """

    def build(self, product):
        page = PRODUCT_TEMPLATE.copy()

        page["name"] = product["name"]
        page["concentration"] = product["concentration"]
        page["skin_type"] = product["skin_type"]
        page["ingredients"] = ingredients_block(product)
        page["benefits"] = benefits_block(product)
        page["usage"] = product["usage"]
        page["price"] = price_block(product)

        return page
