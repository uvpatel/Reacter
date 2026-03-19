
from openai import OpenAI
import os
# import markdown

from markdown_it import MarkdownIt
from mdit_plain.renderer import RendererPlain



parser = MarkdownIt(renderer_cls=RendererPlain)


client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Explain the importance of fast language models",
    model="openai/gpt-oss-20b",
)
print(parser.render(response.output_text))
