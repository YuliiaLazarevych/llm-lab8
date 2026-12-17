import gradio as gr
import os
from google import genai


def rewrite_text(api_key, text, style):
    if not api_key or not text.strip():
        raise gr.Error("Please enter your API key and text.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    Rewrite the following text in a {style} style.
    Preserve the original meaning and language.
    Return only the rewritten text without any comments.

    Text: {text}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text.strip()


demo = gr.Interface(
    fn=rewrite_text,
    inputs=[
        gr.Textbox(label="Gemini API Key", type="password"),
        gr.Textbox(label="Original text", lines=5),
        gr.Dropdown(
            choices=["Formal", "Casual", "Academic",
                     "Simple", "Professional"],
            value="Formal",
            label="Writing style"
        )
    ],
    outputs=gr.Textbox(label="Rewritten text", lines=5),
    title="AI Text Style Converter",
    description="Rewrite your text in different styles using Gemini AI.",
    flagging_mode="never"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )