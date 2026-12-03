# Quantisation results

I tested my fine-tuned model (Qwen2.5-0.5B-Instruct with my v2 LoRA adapter) at two precision levels, to see how much memory it needs and how much accuracy it loses. I ran both on a Tesla T4 GPU in Google Colab (free tier), using my 33-item acronym test set.

| Setting | Memory (model weights) | Speed | Correct |
|---|---|---|---|
| fp16 | 1005 MB | 8.5 tokens/s | 31/33 |
| 4-bit (NF4) | 491 MB | 5.0 tokens/s | 30/33 |

# What I noticed

- 4-bit cut memory roughly in half, from 1005 MB to 491 MB. Both are far below the 8 GB limit.
- 4-bit was slower, not faster. I expected a speed-up, but on a model this small the extra work of unpacking the 4-bit weights seems to cost more than it saves. I didn't dig into the reason, so this is my guess.
- The score dropped by one item (31 to 30). With only 33 test items, one item is within noise, so I can't say 4-bit really hurts accuracy.
- Memory is the size of the loaded weights only. I did not measure peak memory during generation.

# What I did not do

I also tried 8-bit, but it printed so many warnings that my notebook froze, so I left it out. I did not measure speed on a CPU.
