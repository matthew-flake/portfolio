# Models

Put the files in the standard ComfyUI folders. The names below are the ones used in the workflows; if your copies are named differently, change the loader nodes to match.

## Z-Image-Turbo (images 01–03, 13, 14, 16, 31)

| File | Folder | Source | Licence |
|---|---|---|---|
| `z-image-turbo-fp8-e4m3fn.safetensors` | `models/diffusion_models` | fp8 conversion of [Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo). The bf16 file `z_image_turbo_bf16.safetensors` from [Comfy-Org/z_image_turbo](https://huggingface.co/Comfy-Org/z_image_turbo) works too, but needs more VRAM. | Apache 2.0 |
| `qwen_3_4b.safetensors` | `models/text_encoders` | [Comfy-Org/z_image_turbo](https://huggingface.co/Comfy-Org/z_image_turbo) | Apache 2.0 |
| `ae.safetensors` | `models/vae` | [Comfy-Org/z_image_turbo](https://huggingface.co/Comfy-Org/z_image_turbo) | Apache 2.0 |

Settings: `CLIPLoader` type `lumina2`, `ModelSamplingAuraFlow` shift 3, `KSampler` 8 steps, cfg 1, `res_multistep` / `simple`.

## FLUX.2 [klein] 4B (images 04–12, 15, 17–30, 32–34)

| File | Folder | Source | Licence |
|---|---|---|---|
| `flux-2-klein-4b-fp8.safetensors` | `models/diffusion_models` | [Black Forest Labs: FLUX.2 [klein]](https://bfl.ai/models/flux-2-klein), 4B distilled model, fp8 | Apache 2.0 (the 9B models use a different, non-commercial licence) |
| `qwen_3_4b.safetensors` | `models/text_encoders` | Qwen3-4B text encoder for FLUX.2 [klein] 4B | Apache 2.0 |
| `flux2-vae.safetensors` | `models/vae` | FLUX.2 VAE | see the Black Forest Labs model card |

Settings: `CLIPLoader` type `flux2`, `Flux2Scheduler` 4 steps, `CFGGuider` cfg 1, `euler`. Reference images (optionally cropped with `ImageCrop`) go through `ImageScaleToTotalPixels` (1 MP) → `VAEEncode` → `ReferenceLatent`.

## Page layout

The page layout uses no models, only core nodes: `EmptyImage`, `LoadImage`, `ImageScale`, `TextOverlay`, `ImageCompositeMasked`, `SaveImage`. The vehicle sheet also uses `ImageCrop` and `ImageFromBatch`.

Check the current licence on each model card before any commercial use. Licences can change, and this table is not legal advice.


# Part 2 models (cloud run)

All files come from the Hugging Face repositories linked in the workflow notes. Folder names follow the workflows.

| Use | Model | Licence (check the model card) |
|---|---|---|
| Image to video | Wan 2.2 I2V A14B, GGUF Q6 with lightx2v 4-step distill (`jayn7/WAN2.2-I2V_A14B-DISTILL-LIGHTX2V-4STEP-GGUF`) | Apache 2.0 |
| Character animation | Wan 2.2 Animate 14B fp8 (`Kijai/WanVideo_comfy_fp8_scaled`) + LoRAs from `Kijai/WanVideo_comfy` | Apache 2.0 |
| Talking head | Wan 2.1 I2V 14B 480p fp8 + InfiniteTalk patch, wav2vec2 audio encoder | Apache 2.0 |
| Video with sound | LTX-2 19B distilled and dev fp8 (`Lightricks/LTX-2`), Gemma 3 12B text encoder | LTX-2 community licence |
| Voices | Qwen3-TTS 1.7B (VoiceDesign, CustomVoice, Dialogue) via ComfyUI-Qwen-TTS | Apache 2.0 |
| Music | ACE-Step 1.5 XL Turbo (`Comfy-Org/ace_step_1.5_ComfyUI_files`) | Apache 2.0 |
| Images | SD 1.5 Juggernaut Reborn, Z-Image-Turbo (fp8, AIO, GGUF), FLUX.1 dev and Qwen-Image in Nunchaku 4-bit, FLUX.2 [klein] 4B and 9B | varies: FLUX.1 dev and FLUX.2 [klein] 9B are non-commercial |
| Upscale | 4x NMKD Siax, SeedVR2 7B, Fluxmania (Nunchaku) | varies |

Because some of these models are licensed for non-commercial use only, the Part 2 images and clips are shared for portfolio purposes under the same CC BY-NC 4.0 licence as the rest.
