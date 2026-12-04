"""Offline demo: acronym expander (LoRA v2) and summariser (base model, adapter off)."""
import argparse, os, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

BASE = "Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER = "lora_acronym_v2"   # folder with the unzipped adapter files
offline = os.environ.get("HF_HUB_OFFLINE") == "1"
device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float16 if device == "cuda" else torch.float32

tok = AutoTokenizer.from_pretrained(BASE, local_files_only=offline)
model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=dtype, local_files_only=offline).to(device)
model = PeftModel.from_pretrained(model, ADAPTER).eval()

def generate(prompt, max_new_tokens):
    msgs = [{"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    inp = tok(text, return_tensors="pt").to(device)
    with torch.no_grad():
        out = model.generate(**inp, max_new_tokens=max_new_tokens, do_sample=False)
    return tok.decode(out[0][inp["input_ids"].shape[1]:], skip_special_tokens=True).strip()

def expand(term, sentence):
    prompt = (f"In Indian defence procurement, what does '{term}' stand for in this sentence? "
              f"Sentence: {sentence}\nAnswer with only the expansion, no explanation.")
    return generate(prompt, 30)

def summarise(text):
    prompt = ("Summarise the passage below in at most 120 words. Use ONLY facts stated in the passage. "
              "Do not add any fact, number, name or opinion that is not in the passage.\n\nPassage:\n" + text)
    with model.disable_adapter():      # the summariser is the base model, not fine-tuned
        return generate(prompt, 200)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Defence document assistant (offline)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("expand")
    e.add_argument("--term", required=True)
    e.add_argument("--sentence", required=True)
    s = sub.add_parser("summarise")
    s.add_argument("--file", required=True)
    a = ap.parse_args()
    if a.cmd == "expand":
        print(expand(a.term, a.sentence))
    else:
        print(summarise(open(a.file, encoding="utf-8").read()))