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


# Part 3 models (cloud run, December 2026)

Most files are the int8 "convrot" builds published by Comfy-Org; the tutorial workflows download them into these folders. Licences were read from the Hugging Face model cards on 7 December 2026.

| Use | Model (repository) | Shown in | Licence (check the model card) |
|---|---|---|---|
| Image to 3D, PBR textures | TRELLIS.2 4B (`microsoft/TRELLIS.2-4B`, int8 build from `Comfy-Org/TRELLIS.2`) | project 20 | MIT |
| Image encoder for both 3D models | DINOv3 ViT-L (`dino_v3_L_naf_fp32` from `Comfy-Org/Pixal3D`) | project 20 | DINOv3 License (Meta) |
| Image to 3D, vertex colours, multi-view | Pixal3D (`TencentARC/Pixal3D` via `Comfy-Org/Pixal3D`), MoGe-2 normals (`Comfy-Org/MoGe`) | project 20 | MIT |
| Image edit, relight, sheets | FLUX 3 [klein] (`black-forest-labs/flux-3-image-klein-comfy`, gated) | projects 21–23 | FLUX Kommunity License (see BFL's licence file) |
| Image edit, sheets, team shot | Qwen-Image 2.1 (`Comfy-Org/Qwen-Image-2.1`) | projects 21, 22 | Qwen Research License: non-commercial, research and evaluation only |
| Turnaround sheet | FLUX.2 [klein] 9B int8 | project 21 | non-commercial (FLUX.2 [klein] 9B licence) |
| Text to image, outfit transfer, identity edit | Krea 2 Turbo (`Comfy-Org/Krea-2`), outfit-transfer LoRA (`AliveAi/Krea-2-Edit-Outfit-Transfer`), identity-edit LoRA (`conradlocke/krea2-identity-edit`) | projects 21–23 | Krea 2 Community License; the identity-edit LoRA has its own v2 licence; the outfit LoRA states none |
| Text encoder for the Krea 2 edits | Qwen3-VL-4B "Heretic" (`DreamFast/Qwen3-VL-4b-Heretic-ComfyUI`) | projects 21, 22 | Apache 2.0 |
| Text to image | Boogu Image 0.1 Turbo (`Comfy-Org/Boogu-Image`) | project 23 | Apache 2.0 |
| Product ad | Ming-Image 0.1 Design (`Comfy-Org/Ming-Image`) | project 23 | MIT |
| Creative upscale | P-H3 Image (`PrunaAI/p-h3-image-comfy`) | project 23 | MiniMax H3 Community License |
| Dance transfer | SCAIL 2 on Wan 2.1 14B (`Comfy-Org/SCAIL-2`) | project 24 | MIT (Wan 2.1: Apache 2.0) |
| Image to video, lip-sync | MiniMax H3 (`Comfy-Org/MiniMax-H3`), FastH3 and turbo LoRAs (`FastVideo/FastVideo-FastH3-Comfy`, `lightx2v/Minimax-h3-Turbo`) | project 24 | MiniMax H3 Community License: products built with it show "Powered by MiniMax H3"; extra terms for commercial use |
| Music (tested, not shown) | MiniMax Music 3 (`Comfy-Org/MiniMax-Music-3`) | – | Apache 2.0 |
| Text to image (tested, not shown) | MOSS Image (`Comfy-Org/MOSS-Image`) | – | Apache 2.0 |

**FLUX 3 [klein] files.** The official Comfy repository is gated, and the cloud machine had no Hugging Face login, so the run used public copies under the same file names: the diffusion model from `rootlocalghost/flux-3-image-klein-int8` (same ComfyUI tensor layout and metadata as the official build) and the text encoder from `unsloth/flux-3-image-klein-FP8`. Both state the FLUX Kommunity License. To reproduce, download the official files after accepting the licence on Hugging Face.

Qwen-Image 2.1 and the FLUX models are shown here as a non-commercial model evaluation, which is also why all media in this repository are CC BY-NC 4.0.

# Part 5 models (local run)

| File | Folder | Use | Licence |
|---|---|---|---|
| `z-image\z-image-turbo-fp8-e4m3fn.safetensors`, `zimage\qwen_3_4b.safetensors`, `zimage\ae.safetensors` | `diffusion_models`, `text_encoders`, `vae` | model photo and packshots (images 70–74), same settings as Part 1 | Apache 2.0 |
| `flux2\flux-2-klein-base-4b-fp8.safetensors` | `models/diffusion_models` | try-ons, colourways and scenes (75–87): the **base** (non-distilled) FLUX.2 [klein] 4B in fp8 | Apache 2.0 |
| `zimage\qwen_3_4b.safetensors` (type `flux2`), `flux\flux2-vae.safetensors` | `text_encoders`, `vae` | text encoder and VAE for FLUX.2 [klein] 4B | Apache 2.0 / see the Black Forest Labs model card |

Settings for the base model: `Flux2Scheduler` 12 steps, `CFGGuider` cfg 4 with an empty negative prompt, `euler`. Each reference goes through `ImageScaleToTotalPixels` (1 MP) → `VAEEncode` → `ReferenceLatent`, chained on both the positive and the negative conditioning. The distilled 4B file used in Part 1 (4 steps, cfg 1) is faster, but it was not on the machine for this run.
