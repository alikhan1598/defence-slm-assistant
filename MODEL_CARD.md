# Model Card: Defence-SLM Assistant (LoRA v1)

## Model Details
- **Base Model:** [Yahan base model ka naam likhein, e.g., Qwen/Qwen2-0.5B-Instruct or TinyLlama] *(Note: Apne demo.py se check kar lein konsa base model use ho raha hai)*
- **Model Type:** Parameter-Efficient Fine-Tuning (PEFT) using LoRA (Low-Rank Adaptation).
- **Task:** Domain-specific acronym expansion and fact-safe summarisation for Indian Defence Acquisition Procedure (DAP) documents.
- **Language:** English.

## Intended Use
This model is designed to assist in reading and processing Indian defence procurement documents. 
- **Primary Use:** Expanding domain-specific acronyms (e.g., IC to Indigenous Content) and generating short, fact-safe summaries of DAP passages.
- **Out-of-Scope Use:** This model should *not* be used for general-purpose chat, legal advice, or processing documents outside the defence procurement domain.

## Training Data
The model was fine-tuned on a custom dataset derived from Defence Acquisition Procedure (DAP) texts. 
- **Acronym Test Set:** 33 items (hard cases like QR, L1, and IP).
- **Summarisation Data:** Curated DAP passages focusing on procurement rules and categorisation.

## Performance & Limitations
- **Acronym Expansion:** The LoRA v1 adapter significantly improves performance on the test set, scoring **26/33**, compared to the base model's **5/33**.
- **Weaknesses:** The model still struggles with certain ambiguous acronyms, specifically **QR**, **L1**, and **IP**. 
- **Summarisation:** The model is fine-tuned to avoid hallucinations. However, because it is a small language model, it may occasionally generate slight structural errors or miss nuanced context in complex paragraphs.

## Environmental Impact & Offline Capability
- The model is highly optimized for local use and can run entirely offline on a standard laptop CPU once the base model is cached. 
- It requires no API calls to external servers, ensuring data privacy for sensitive defence documents.

## How to Use (Local Demo)
1. Ensure you have the base model and the `lora_acronym_v2` adapter downloaded.
2. Run the demo script:
   ```bash
   python demo.py expand --term IC --sentence "The vendor must meet minimum 30% IC."
