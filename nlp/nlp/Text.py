

# # from transformers import AutoTokenizer, AutoModelForSeq2SeqLM #type:ignore
# # import sys

# # def load_model_for_pair(src: str, tgt: str):
# #     """
# #     Attempts to load Helsinki-NLP/opus-mt-{src}-{tgt}.
# #     Raises RuntimeError if not available.
# #     """
# #     model_name = f"Helsinki-NLP/opus-mt-{src}-{tgt}"
# #     try:
# #         tokenizer = AutoTokenizer.from_pretrained(model_name)
# #         model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
# #         return tokenizer, model, model_name
# #     except Exception as exc:
# #         raise RuntimeError(f"Could not load model {model_name}: {exc}") from exc

# # def translate_text(tokenizer, model, texts, max_length=256):
# #     """
# #     Translate a list of texts and return list of translated strings.
# #     """
# #     # Tokenize - use padding for batch-friendly behavior
# #     inputs = tokenizer(texts, return_tensors="pt", padding=True, truncation=True)
# #     with torch.no_grad() if "torch" in sys.modules else nullcontext():
# #         generated = model.generate(**inputs, max_length=max_length)
# #     # decode and return
# #     return tokenizer.batch_decode(generated, skip_special_tokens=True)

# # # small compatibility helper for torch.no_grad conditional
# # try:
# #     import torch #type:igonre
# #     from contextlib import nullcontext
# # except Exception:
# #     # If torch isn't available, the earlier pip install step should have installed it.
# #     raise

# # def main():
# #     print("Interactive Translator (Helsinki-NLP / opus-mt)")
# #     print("Enter language codes using ISO 639-3-ish codes used by the Helsinki models, e.g. 'en' for English, 'de' for German, 'fr' for French, 'es' for Spanish.")
# #     src = input("Source language code (e.g. en): ").strip()
# #     tgt = input("Target language code (e.g. de): ").strip()
# #     text = input("Sentence to translate: ").strip()

# #     if not src or not tgt or not text:
# #         print("Source, target, and text are required. Exiting.")
# #         return

# #     try:
# #         tokenizer, model, model_name = load_model_for_pair(src, tgt)
# #     except RuntimeError as e:
# #         print(e)
# #         print("Common causes: model for this exact pair may not exist. Try another pair (for example en-de, en-fr, en-es, en-hi etc.).")
# #         return

# #     print(f"Using model: {model_name}")
# #     # Single sentence translation
# #     inputs = tokenizer([text], return_tensors="pt", padding=True, truncation=True)
# #     with torch.no_grad():
# #         generated = model.generate(**inputs, max_length=256)
# #     translated = tokenizer.batch_decode(generated, skip_special_tokens=True)[0]

# #     print("\nTranslation:")
# #     print(translated)

# # if __name__ == "__main__":
# #     main()


# from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

# model_name = "facebook/m2m100_418M"

# tokenizer = M2M100Tokenizer.from_pretrained(model_name)
# model = M2M100ForConditionalGeneration.from_pretrained(model_name)

# # Input
# text = "I want to learn Hindi"

# # Set source language
# tokenizer.src_lang = "en"

# encoded = tokenizer(text, return_tensors="pt")

# # Generate translation (to Hindi)
# generated_tokens = model.generate(
#     **encoded,
#     forced_bos_token_id=tokenizer.get_lang_id("te")
# )

# translated = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)

# print("Translated:", translated[0])



from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "facebook/nllb-200-distilled-600M"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

text = "I want to learn Telugu"

# Encode
inputs = tokenizer(text, return_tensors="pt")

# Generate (English → Telugu)
translated_tokens = model.generate(
    **inputs,
    forced_bos_token_id=tokenizer.convert_tokens_to_ids("tel_Telu")
)

# Decode
result = tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)

print("Translated:", result[0])