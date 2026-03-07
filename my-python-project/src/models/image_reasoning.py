def run_model():
    """Encapsulate the image reasoning logic so it can be imported and invoked."""
    # re-run steps within function scope
    import os
    from transformers import (
        BlipProcessor, 
        BlipForConditionalGeneration,
        AutoTokenizer,
        AutoModelForSeq2SeqLM
    )
    from PIL import Image
    import torch

    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    caption_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

    # Construct path relative to the models directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "images", "man-elephant.jpg")
    
    if not os.path.exists(image_path):
      print(f"Warning: Image not found at {image_path}")
      print(f"Please place your image at: {image_path}")
      return
    
    image = Image.open(image_path)
    inputs = processor(image, return_tensors="pt")
    out = caption_model.generate(**inputs, max_new_tokens=30)
    caption = processor.decode(out[0], skip_special_tokens=True)
    print("Generated Caption:", caption)

    question = "What might be the relationship between them?"

    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-large")
    reasoner = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-large")

    prompt = f"Image description: {caption}\nQuestion: {question}\nAnswer in one or two sentences:"
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = reasoner.generate(**inputs, max_new_tokens=50)
    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print("\nReasoning Response:", answer)

