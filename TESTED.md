# Part 1: local run

Part 1 (projects 01–12, pages 1–15) was generated and laid out on the same machine I used for the workflows in both books. Parts 2 and 3 ran in the cloud; see their sections below.

| | |
|---|---|
| CPU | Intel Core i5-14400F |
| RAM | 32 GB |
| GPU | NVIDIA GeForce RTX 5060, 8 GB VRAM |
| OS | Windows 11, 64-bit |
| ComfyUI | 0.39 (portable install), Python 3.12 |
| Custom nodes | none: every Part 1 workflow uses core nodes only |

## Measured times

These are wall-clock times reported by ComfyUI for each queued job.

| Job | Model | Steps | Images | Total time | Per image (model already loaded) |
|---|---|---|---|---|---|
| Key visual, sketch, packshot | Z-Image-Turbo (fp8) | 8 | 3 | 58.4 s (including model load) | ~16 s |
| Character sheet, scenes, renders, product looks | FLUX.2 [klein] 4B (fp8) | 4 | 9 | 82.4 s (including model load) | ~9.5 s |
| Re-render of the rain scene | FLUX.2 [klein] 4B (fp8) | 4 | 1 | 9.5 s | ~9.5 s |
| Page layout, first 6 pages | core image nodes, no model | – | 6 | 1.8 s | ~0.3 s |
| Game art: vehicle, naval and desert key art | Z-Image-Turbo (fp8) | 8 | 3 | 63.7 s (including model load) | ~16 s |
| Game art: sheets, casual assets, character and skins | FLUX.2 [klein] 4B (fp8) | 4 | 9 | 69.2 s (including model load) | ~7 s |
| Game art: re-renders after review | FLUX.2 [klein] 4B (fp8) | 4 | 5 | 42.0 s | ~8 s |
| Page layout, game pages + setup page | core image nodes, no model | – | 6 | 3.2 s | ~0.5 s |
| Rebuilt vehicle sheet: side, front and 3/4 candidates | FLUX.2 [klein] 4B (fp8) | 4 | 9 | ~95 s (including model load) | ~8.5 s |
| Camouflage skins, icon sets, room "before" | FLUX.2 [klein] 4B (fp8) | 4 | batches of 3 | ~25 s per batch | ~8 s |
| Semi-realistic fishing key art | Z-Image-Turbo (fp8) | 8 | 3 | – | ~16 s |
| Page layout, five new and one updated page | core image nodes, no model | – | 6 | under 8 s for all six | – |

## Notes

- Both diffusion models use fp8 weights so they fit in 8 GB of VRAM. Between the Z-Image and FLUX.2 jobs I freed memory with ComfyUI's `/free` endpoint so the two models were never loaded at the same time.
- Resolutions were kept around 1 MP (for example 1536 × 864, 1344 × 768, 864 × 1152, 1216 × 832).
- I review every image by eye. Two outputs from the first set were rejected and regenerated. In one, the product looked too close to an existing commercial design. In the other, the neon signs came out as garbled text, so the new prompt asks for abstract neon shapes and no lettering.
- In the game set, five images were regenerated after review: the vehicle sheet showed six near-identical side views instead of three distinct views, the icon set repeated one item, two skins had pseudo-lettering on signs, and two skins lost the character's hair colour or face. The new prompts ask for exactly three views, list each icon once, and ask for no signs and a visible face and hair. The first versions of the three skins are kept in `images/32–34` and shown on the process page.
- The second vehicle sheet still showed three slightly different tanks (different turrets and wheel counts). I rebuilt it: each view is now generated separately from the key art, I picked the candidates that match (five road wheels, tall cupola, muzzle brake, drum on the rear deck), and the views are composited in the same graph. The camouflage skins use the side view from that sheet as their reference.
- Rejected in the new set: icon and fishing candidates that contained lettering, a woodland skin with a fake signature in the corner, and skins whose wheel count or turret did not match the sheet.
- With both models cached, one batch failed with an out-of-memory error in system RAM. Calling `/free` before the next batch fixed it.
- `TextOverlay` sets `font_size` as a percentage of the strip height, with a maximum of 50%. The page workflows size each text strip to stay within that limit.


# Part 2: cloud run

| | |
|---|---|
| GPU | NVIDIA A40, 48 GB VRAM (RunPod, on demand) |
| RAM | 50 GB |
| ComfyUI | 0.45 (RunPod official template, CUDA 12.8), PyTorch 2.10 |
| Custom nodes | WanVideoWrapper, WanAnimatePreprocess, VideoHelperSuite, KJNodes, GGUF, Nunchaku, Qwen-TTS, SeedVR2, Easy-Use, rgthree and others (see MODELS.md) |

## Measured times (A40)

Wall-clock time per queued job, as reported by my test runner. Each job is the first run after the previous model group was unloaded, so model loading is included.

| Job | Time |
|---|---|
| Wan 2.2 I2V 14B (GGUF Q6) + 4-step distill, 3 s | 83 s |
| Wan 2.2 I2V + eye-in LoRA, 3 s | 88 s |
| Wan 2.2 Animate 14B fp8, 16 fps, 832×480 | 313 s |
| Wan 2.2 Animate, 24 fps, 832×480 | 401 s |
| Wan 2.2 Animate, 24 fps, 1280×720 HD | 681 s |
| Wan InfiniteTalk, 3.5 s | 190 s |
| Wan InfiniteTalk, 9 s | 286 s |
| Wan InfiniteTalk, 10.7 s | 398 s |
| LTX-2 19B distilled fp8, image to video with audio, 4.8 s | 103 s |
| LTX-2 19B dev fp8, audio-sync, 9 s at 1280×1280 | 443 s |
| Qwen3-TTS VoiceDesign 1.7B, ~11 s of speech | 21 s |
| Qwen3-TTS two-voice dialogue, 15 s | 37 s |
| ACE-Step 1.5 XL Turbo, 120 s of music | 33 s |
| SD 1.5 Juggernaut Reborn | 9 s |
| Z-Image-Turbo fp8 AIO | 15 s |
| Z-Image-Turbo GGUF Q4 | 24 s |
| FLUX.1 dev Nunchaku int4 | 25 s |
| Qwen-Image Nunchaku int4 (8-step lightning) | 61 s |
| FLUX.2 [klein] 4B fp8 | 9 s |
| FLUX.2 [klein] 9B fp8 | 15 s |
| FLUX.2 [klein] 9B two-image edit | 15 s |
| Upscale: 4x model only | 6 s |
| Upscale: Z-Image re-render | 64 s |
| Upscale: Fluxmania Nunchaku | 76 s |
| Upscale: SeedVR2 7B | 127 s |

## Notes

- Part 2 was run as a batch: every workflow got a new game-ad prompt and inputs taken from the Part 1 images, then the runner queued them through the ComfyUI API one by one.
- Voices, the music theme and the driving clips for later workflows were generated first, in the same run, and fed in as inputs.
- Part 2 pages were laid out with a short Pillow script in the same style as Part 1, because the cloud machine was already shut down.
- Rejected or not shown: runs that failed on missing files or node version mismatches. They are listed under *Test results* below, not hidden. The two-dancer SCAIL clip that failed in the first run (the motion clip had only one dancer) passed in the December rerun with a two-dancer clip.


# Part 3: cloud run (December 2026)

| | |
|---|---|
| GPU | NVIDIA A40, 48 GB VRAM, 50 GB RAM (RunPod, on demand) |
| ComfyUI | RunPod template 0.45, updated with `git pull` to the current version on 7 December 2026 |
| Custom nodes | ComfyUI-Pixaroma, KJNodes, krea2edit and the nodes listed in the tutorial workflows |

## Measured times (A40)

First run of each job, model loading included.

| Job | Time |
|---|---|
| TRELLIS.2 4B, image to 3D with PBR textures, decimated to 150k faces | 18.5 min |
| Pixal3D, image to 3D | 355 s |
| Pixal3D multi-view (4 images) | 342 s |
| FLUX 3 [klein], one-image edit | 58 s |
| FLUX 3 [klein], three relights in one queue | 142 s |
| FLUX 3 [klein], character sheet | 112 s |
| Qwen-Image 2.1, one-image edit | 60 s |
| Qwen-Image 2.1, character sheet | 127 s |
| Qwen-Image 2.1, team shot from 6 images | 414 s |
| FLUX.2 [klein] 9B, turnaround (4 views) | 89 s |
| Krea 2 Turbo, 1 MP / 2K | 30 s / 76 s |
| Krea 2 + LoRA edits | 128–129 s |
| Boogu Image Turbo | 43 s |
| Ming-Image 0.1, ad from two pictures | 113 s |
| P-H3, creative upscale | 104 s |
| SCAIL 2, dance transfer | 582 s |
| MiniMax H3, reference + audio sync (speak / sing) | 191 s / 333 s |
| MiniMax H3, picture to video / talking picture | 319 s / 390 s |
| MiniMax H3, timeline in scenes | 849 s |
| MiniMax Music 3, one song | 340 s |

## Notes

- The run fed my Part 1 images into the tutorial workflows and was meant to replace their prompts too. The prompt swap failed in 37 of the 49 workflows: the Pixaroma prompt node keeps its text in the node's properties, not in its widget value, so those jobs ran with the tutorials' default prompts. The workflows were still tested, but the pages only use outputs where my references carry the result, and every caption says whose prompt it is. Outputs where the default prompt brought in other characters, a mascot or a brand name are not shown.
- TRELLIS.2 with the tutorial's 700k-face target spent over 40 minutes in the CPU UV unwrap and hit the time limit. With 150k faces it finished in 18.5 minutes.
- The SCAIL 2 video loader refused the clip when ComfyUI already held other models in RAM (the container limit is 50 GB). It passed after a ComfyUI restart.
- Pixal3D multi-view: I used a mirrored side view as the "right" view, which gave the tank a second gun. A true right-side view is needed.
- Qwen-Image 2.1 team shot (6 references): every face held, but two outfits drifted. Fergus's reference shows only his face, so the model dressed him in Nova's yellow coat, olive trousers and red boots; the second Nova reference (the greenhouse still) came out in a fur-trimmed coat close to the courier's winter and nomad skins. The tutorial's default prompt also calls three of the six people men, while the cast has one. Next run: full-body references for everyone and a prompt that names each person with their outfit.
- The Pixaroma *Load 3D* node takes its image from the browser's 3D viewport, so the "3D model to image" workflow cannot run through the API alone.
- The page images are rendered from the GLB files with a small software renderer, because the cloud machine was already shut down.
- The cover's hardware line was updated by hand for Parts 2 and 3; the cover workflow in `workflows/pages/` still has the Part 1 text.
- In December 2026 page 15 (Setup & method) was rebuilt to cover all three parts, and page 28 was added with links to every clip, voice line, music track and 3D model. Both were laid out with the same Pillow script as pages 16–27, so `workflows/pages/15_setup_method.json` now describes the earlier Part 1 version of that page.

# Test results

All workflows from both cloud runs went through the same runner. "OK" means ComfyUI finished the job and wrote the expected files; I then checked every file by eye or by length.

| Run | Jobs | OK | Problems |
|---|---|---|---|
| Parts 1–2 of the course (EP01–EP20) | 147 | 124, plus 3 that save no file by design | 3 skipped (paid API nodes); 5 note-only or label-only workflows with no outputs; 8 runs of the interactive Pixaroma editors (3D Builder, Crop, Image Composer, Paint in EP11 and EP13) that return a blank canvas without the browser UI; 2 Qwen3-TTS voice-clone outputs cut short (1.3 s and 1.8 s for 4–5 s lines, EP07 3 and 6); 2 errors (below) |
| Part 3 of the course (EP21–EP42) | 49 | 48 | 1 error (below); 37 ran with the tutorial's default prompts (see notes) |

Errors that remain:

- **EP07 7, Qwen3-TTS multi-voice dialogue:** "Script and Role Bank are required". The Role Bank inputs do not survive the conversion to API format.
- **EP02, Nunchaku Z-Image Turbo:** the Nunchaku loader fails with `'NoneType' object has no attribute 'dtype'`, also with the standard text encoder. Looks like a version mismatch between the loader and the model file.
- **EP33 5, FLUX.2 [klein] 9B "3D model to image":** needs the browser's 3D viewport (see notes).

Fixed during the runs: shifted widget values after node updates (RMBG, SDMatte, SAM3, Qwen3-TTS), a memory check in AudioReact and SCAIL 2, missing audio tracks on input clips, a gated FLUX 3 [klein] repository, and time limits for QwenVL and TRELLIS.2.

# Part 5: fashion and product (local run, 21 December 2026)

Same PC as Part 1 (RTX 5060 8 GB, 32 GB RAM, Windows 11, ComfyUI 0.39 Easy-Install), core nodes only. Jobs were queued through the ComfyUI API one at a time; memory was freed with `/free` between the Z-Image and the FLUX.2 [klein] jobs.

## Measured times

| Job | Model | Steps | References | Time per image |
|---|---|---|---|---|
| Model photo, four packshots | Z-Image-Turbo fp8 | 8 | – | 17.2–21.8 s (first one includes model load) |
| Try-on: model + garment | FLUX.2 [klein] 4B base fp8, CFG 4 | 12 | 2 | 70.0–73.0 s |
| Try-on with a fabric close-up as a third reference | same | 12 | 3 | 106.8 s |
| Colourway, café scene, street scene | same | 12 | 1 | 38.9–40.8 s |
| The two saved workflows, re-run from the ComfyUI interface with a new seed | same | 12 | 2 / 1 | 70.8 s / 40.8 s |

## Quality check

`tools/qc_part5.py` measures four things (results in `tools/qc_part5_results.json`):

| Check | Method | Kept images |
|---|---|---|
| Face identity | SSIM of the face crop of the base photo (OpenCV face detector, box padded 25 %), matched in each try-on within ±40 px | 0.86 (coat), 0.91 (cardigan), 0.89 (dress) |
| Garment colour | CIEDE2000 between median Lab of a packshot patch and a patch on the worn garment | 4.5 (coat), 3.3 (cardigan), 3.5 (dress) |
| Product shape | IoU of the bag silhouette (pixels away from the background colour) against the original packshot | 0.99 (cognac), 0.99 (olive), 0.93 (cream) |
| Hardware colour | median Lab b* of the clasp | original 20.8; cognac 15.3, olive 14.4, cream 21.6 |

## Notes

- Garment colour depends on where it is measured. On the cardigan a lit panel gives 3.3, a shadowed fold next to the arm 17–28, because folds and shading on a body are darker than a flat lay under even light. The patches are listed in `tools/qc_part5_patches.json`; I measured on lit areas and treat the number as a guide.
- The coat's brushed, slightly hairy wool came out smooth with a fine woven texture. Describing the surface in the prompt (image 83) added a little texture and cost a bit of face similarity (0.85). Adding a 384 × 384 crop of the fabric as a third reference (image 84) made the model paste the swatch onto the front of the coat as a patch, so it was rejected. I kept the first version. For client work the next step would be a fabric LoRA or a detail pass on the garment only.
- The gold clasp of the bag turned silver in the cognac and cream versions (b* 4.2 and 17.5; images 85 and 87). Adding "the clasp stays polished warm gold metal, not silver" fixed the cream bag (21.6). The cognac bag moved to 10.8 with the same seed (image 86) and to 15.3 with a new seed (kept as 78): champagne, still paler than the original. The strap hardware on the cognac bag is still silver. For a client I would fix the hardware with a masked inpaint.
- The packshot prompt asked for a bag with a front flap and one handle; the model drew a tote with two handles and a round clasp. The captions describe what is in the image.
- Two of the packshots show a dress form instead of a ghost mannequin. That is a normal packshot style, so I kept them.
