import gradio as gr

def answer(question):
    return f"سؤالك كان: {question}"

demo = gr.Interface(
    fn=answer,
    inputs=gr.Textbox(label="اسأل عن قانون العمل", rtl=True),
    outputs=gr.Textbox(label="الجواب", rtl=True),
    title="مساعد قانون العمل الأردني",
)

if __name__ == "__main__":
    demo.launch()