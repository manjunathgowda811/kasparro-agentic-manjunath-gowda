import sys
import os
import json


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.data_parser_agent import DataParserAgent
from agents.question_generator_agent import QuestionGeneratorAgent
from agents.faq_agent import FAQAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_agent import ComparisonAgent


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def run():
    product = DataParserAgent().parse()
    questions = QuestionGeneratorAgent().generate(product)

    faq = FAQAgent().build(product, questions)
    product_page = ProductPageAgent().build(product)
    comparison = ComparisonAgent().build(product)

    save_json("output/faq.json", faq)
    save_json("output/product_page.json", product_page)
    save_json("output/comparison_page.json", comparison)

    print("✅ All pages generated and saved in output folder")


if __name__ == "__main__":
    run()
