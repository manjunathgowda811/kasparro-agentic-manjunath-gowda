from templates.faq_template import FAQ_TEMPLATE
from logic_blocks.usage_block import usage_block
from logic_blocks.safety_block import safety_block





class FAQAgent:
    """
    Responsibility:
    - Build FAQ page using questions and product data
    - Return structured FAQ JSON
    """

    def build(self, product, questions):
        faq = FAQ_TEMPLATE.copy()
        faq["items"] = []

        for question in questions[:5]:
            faq["items"].append({
                "question": question,
                "answer": usage_block(product)
            })

        return faq
