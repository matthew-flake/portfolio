# Portfolio 2026

Selected work by **Matthew Flake**, made in **ComfyUI**.

- **Part 1 (projects 01–12):** still images, generated and laid out on a single local machine with an 8 GB GPU, core nodes only. The page layout is a ComfyUI workflow too.
- **Part 2 (projects 13–19):** motion, sound and model comparisons, generated on one rented NVIDIA A40 (48 GB) on RunPod, with custom nodes. The heroes are the same characters and products as in Part 1.
- **Part 3 (projects 20–24):** the models released in the second half of 2026 (3D from one image, new edit models, MiniMax H3 video), tested on the same A40 with the same cast.
- **Part 4 (project 25):** four complete 15-second ads (five files, one in two languages), from voice-over and music to keyframes, shots and the end card, all generated in ComfyUI and assembled with a script.
- **Part 5 (projects 26–28):** fashion and product e-commerce on the same local 8 GB GPU: a packshot put on a model, one product in four colourways, lifestyle scenes, and a measured quality check with the rejected versions next to the kept ones.

> **AI disclosure.** Every image, page, clip, voice line, music track and 3D model in this repository was generated or edited with generative AI models in ComfyUI. The characters, products, vehicles and house are original and do not depict real people. The only exception is the public-domain painting *Lady with an Ermine* used in project 25. In line with Art. 50 of the EU AI Act, the PNG, MP4 and MP3 files carry a machine-readable "AI-generated content" note in their metadata (PNG `Description`, MP4/MP3 `comment`), next to the workflow or prompt the PNGs already embed. See [Compliance and licences](#compliance-and-licences).

📄 **[Download the PDF](matthew-flake-portfolio-2026.pdf)** (31 pages, 1920 × 1080: the 27 project pages of Parts 1–3, a page that links every clip, voice line, music track and 3D model, and the three Part 5 pages)

![Cover](pages/01_cover.png)

## How each part was made

| Part | Where it ran | Software | How | Typical time |
|---|---|---|---|---|
| **1 · stills (01–12)** | My own PC: Intel Core i5-14400F, 32 GB RAM, NVIDIA RTX 5060 8 GB, Windows 11 | ComfyUI 0.39, core nodes only; Z-Image-Turbo and FLUX.2 [klein] 4B in fp8 | One workflow per image, queued through the ComfyUI API; every image checked by eye, rejected ones regenerated; pages laid out in ComfyUI | ~16 s per image (Z-Image-Turbo), ~7–9.5 s (FLUX.2 [klein] 4B) |
| **2 · motion and sound (13–19)** | Rented cloud GPU: NVIDIA A40 48 GB, 50 GB RAM, on RunPod (on demand) | ComfyUI 0.45 (RunPod template), PyTorch 2.10; Wan 2.2, InfiniteTalk, LTX-2, Qwen3-TTS, ACE-Step and others | Pixaroma tutorial workflows with my prompts and my Part 1 images as inputs, queued one by one by my API test runner; voices and music made first and fed into later jobs | 83 s for a 3 s Wan 2.2 clip, 103 s for a 4.8 s LTX-2 clip with sound, 21 s for ~11 s of speech |
| **3 · new models (20–24)** | The same A40 on RunPod, December 2026 | ComfyUI updated on 7 December 2026; TRELLIS.2, Pixal3D, FLUX 3 [klein], Qwen-Image 2.1, Krea 2, MiniMax H3 and others | Pixaroma tutorial workflows with my Part 1 images as references; most prompts are the tutorials' defaults (marked on each page) | 58 s for an image edit, 5–6 min for a 3D model, 3–14 min for a MiniMax H3 clip |
| **5 · fashion and product (26–28)** | My own PC again: RTX 5060 8 GB, 32 GB RAM, December 2026 | ComfyUI 0.39, core nodes only; Z-Image-Turbo fp8 and FLUX.2 [klein] 4B base fp8 | Queued through the ComfyUI API, every image checked by eye and measured with a short OpenCV/scikit-image script (`tools/`); two workflows saved and re-run from the ComfyUI interface | ~17 s per packshot, ~40 s per one-reference edit, ~70 s per try-on with two references |

Hardware, settings, every measured time and every failed job are in [TESTED.md](TESTED.md). Pages 16–28 were laid out with a short Pillow script after the cloud machine was shut down.

## Projects

### 01 · Stylised character pipeline
I designed one original character from a text brief and generated a three-view turnaround sheet. Each later scene uses that sheet as a reference latent, so the face, outfit and proportions stay consistent.

![Character sheet](pages/02_character_sheet.png)
![Character scenes](pages/03_character_scenes.png)

### 02 · Sketch to render: single-family house
A concept sketch is used as the reference for a photoreal day render and a blue-hour variant. The massing, roof pitch and facade carry over from the sketch.

![Arch viz](pages/04_arch_viz.png)

### 03 · One product, three campaign looks
An original product (a ceramic aroma diffuser) is generated once as a packshot and then restaged in three settings. Its shape, materials and details are kept.

![Product](pages/05_product.png)

### 04 · Game art: vehicles and naval key art
Original vehicle designs with no insignia. The cinematic key art is the reference for every view on the design sheet: the side, three-quarter and front views are generated one at a time from it and composited in the same graph, with a turret close-up cropped from the side view.

![Vehicles](pages/06_game_vehicles.png)

### 05 · Casual mobile: room scene and icon set
An isometric room in a casual mobile style and a set of nine item icons generated in one consistent look.

![Casual mobile](pages/07_game_casual.png)

### 06 · Anime character with three skins
An original cel-shaded character turnaround, then three skins generated from it as a reference latent. Face and hair stay the same, while the outfit and setting change.

![Character turnaround](pages/08_game_character.png)
![Character skins](pages/09_game_skins.png)

### 07 · Key art, environments and expressions
A sci-fi desert environment concept, a key art image for a mobile fishing game and one casual character in four expressions.

![Key art and environments](pages/10_game_keyart.png)

### 08 · Vehicle skins and UI icons
Three camouflage skins of the same tank. The side view is cropped from the design sheet inside the graph and used as the reference, so only the paint changes. Two item icon sets: vehicle consumables and sci-fi battle royale loot.

![Vehicle skins and icons](pages/11_game_vehicle_skins.png)

### 09 · Casual makeover: before and after
The finished room from project 05 is the reference for its run-down "before" state, so both frames share the same isometric view, walls and furniture layout.

![Makeover](pages/12_game_makeover.png)

### 10 · Fishing key art in two styles
A semi-realistic render with a recognisable northern pike next to the stylised casual version from project 07.

![Fishing styles](pages/13_game_fishing_styles.png)

### 11 · Process: from sheet to skin
The real first pass of the three skins from project 06 next to the final versions, with the reason each first version was rejected.

![Process](pages/14_process_sheet_to_skin.png)

### 12 · Setup & method
![Setup and method](pages/15_setup_method.png)


## Part 2: motion and sound

![Nova walking](gifs/13_nova_rain_walk.gif) ![Courier kata](gifs/14_courier_kata.gif) ![Fergus talking](gifs/15_fergus_talk.gif) ![Diffuser film](gifs/16_diffuser_film.gif)

### 13 · Nova in motion
The rainy-street still from project 01 becomes a 3-second game-trailer shot (Wan 2.2 image-to-video). A second clip reveals the courier with a camera-move LoRA. [Nova clip](video/13_nova_rain_walk.mp4) · [Courier reveal](video/13_courier_neon_reveal.mp4)

![Nova in motion](pages/16_motion_nova.png)

### 14 · One character, five performances
Wan 2.2 Animate transfers a reference martial-arts clip onto the courier and onto Nova. Face, hair and outfit stay locked to the Part 1 reference sheets. Five variants were rendered (16/24 fps, SD/HD, with and without the original background). [Courier HD](video/14_courier_kata_hd.mp4) · [Nova](video/14_nova_kata.mp4)

![Five performances](pages/17_motion_courier.png)

### 15 · A talking NPC: Fergus the mechanic
Fergus gets a voice designed from a text description (Qwen3-TTS VoiceDesign), then Wan InfiniteTalk lip-syncs his portrait from the expression sheet. Nova gets her own designed voice for a two-character dialogue. [Talking clip](video/15_fergus_talk.mp4) · [Voice](audio/15_fergus_voice_design.mp3) · [Long intro](audio/15_fergus_long_intro.mp3) · [Nova's voice](audio/15_nova_voice_design.mp3) · [Dialogue](audio/15_fergus_nova_dialogue.mp3) · [Courier line](video/15_courier_talk.mp4)

![Talking NPC](pages/18_talking_npc.png)

### 16 · Product film: the Lumen diffuser
The packshot from project 03 becomes a 5-second ad. LTX-2 renders the picture and an ambient soundtrack in one pass. [Film with sound](video/16_diffuser_film.mp4)

![Product film](pages/19_product_film.png)

### 17 · Soundtrack and a music clip
A 2-minute orchestral theme for the fishing game from project 07, written from a text brief in ACE-Step 1.5, and a 9-second LTX-2 clip that syncs the courier to a song. [Theme](audio/17_fishing_game_theme.mp3) · [Music clip](video/17_courier_music_clip.mp4)

![Soundtrack](pages/20_soundtrack.png)

### 18 · Precise edits with references
FLUX.2 [klein] 9B: a decal taken from a second image, a masked inpaint that adds one pendant, and a background swap that keeps the character. Plus ControlNet (sketch to watercolour, neon variant) and a style LoRA.

![Reference edits](pages/21_reference_edits.png)

### 19 · One brief, many models
Similar game-ad briefs through eight model setups of six image models (SD 1.5; Z-Image-Turbo as fp8 AIO, fp8 split and GGUF Q4; FLUX.1 and Qwen-Image in Nunchaku 4-bit; FLUX.2 [klein] 4B and 9B) and four upscalers, with measured A40 times.

![Models and upscalers](pages/22_models_upscale.png)

## Part 3: new models, same cast

![Tank turntable](gifs/20_tank_turntable.gif) ![Courier dance](gifs/24_courier_dance.gif) ![Nova in the greenhouse](gifs/24_nova_greenhouse.gif) ![Fergus, MiniMax H3](gifs/24_fergus_talk_h3.gif)

In Part 3 the reference images are mine (Part 1), but most prompts are the tutorials' defaults. Each caption says which prompts are mine. Outputs where the default prompt brought in someone else's characters or branding are not shown.

### 20 · From one picture to a 3D asset
The tank and the diffuser become textured 3D models: TRELLIS.2 with PBR textures from one crop of the vehicle sheet, Pixal3D from the packshot, and a Pixal3D multi-view run that shows why the views must be real (a mirrored side view produced a second gun). [Tank GLB](3d/20_tank_trellis2.glb) · [Diffuser GLB](3d/20_diffuser_pixal3d.glb)

![3D assets](pages/23_3d_assets.png)

### 21 · Same character, new edit models
Turnarounds and sheets of Nova and the nomad courier from one reference each (FLUX.2 [klein] 9B, Qwen-Image 2.1, FLUX 3 [klein]), and one team shot built from six references. The sheets stay on model; the team shot does not fully: faces hold, but Fergus took Nova's coat and boots and the second Nova got a fur coat. The page shows it as it came out, and the cause is in [TESTED.md](TESTED.md).

![Character consistency](pages/24_character_consistency.png)

### 22 · One house, every season
The Part 1 render relit as snow, night and sunset in one FLUX 3 [klein] queue, a Qwen-Image 2.1 winter edit, and the house used as a set for the courier (Krea 2 with an identity-edit LoRA).

![House seasons](pages/25_house_seasons.png)

### 23 · Product shots and detail
A diffuser from text alone (Krea 2, my prompt), the real Part 1 diffuser with a logo (FLUX 3 [klein]) and in a print ad (Ming-Image 0.1), a photoreal Fergus (Boogu Image, my prompt), a 2K macro (Krea 2, my prompt) and a creative upscale (P-H3).

![Product and detail](pages/26_product_detail.png)

### 24 · The cast in motion
SCAIL 2 transfers a dance onto the courier (my prompt). MiniMax H3 animates Nova and lip-syncs Fergus and the courier. The H3 scripts were the tutorials' defaults, so the clips here are published without sound. Powered by MiniMax H3. [Dance](video/24_courier_dance_scail2.mp4) · [Fergus](video/24_fergus_talk_h3.mp4) · [Nova, greenhouse](video/24_nova_greenhouse_h3.mp4) · [Nova talking](video/24_nova_talk_h3.mp4) · [Nova, timeline](video/24_nova_timeline_h3.mp4) · [Courier singing](video/24_courier_sing_h3.mp4)

![Cast in motion](pages/27_cast_in_motion.png)

## Part 4: 15-second ads

![Lumen](gifs/25_ad_lumen.gif) ![Smocza Iskra](gifs/25_ad_smocza_iskra.gif) ![Ermine Tea](gifs/25_ad_ermine_tea.gif) ![Forest Pals](gifs/25_ad_forest_pals_en.gif)

### 25 · Four ads, one pipeline
Each ad runs the same chain: a voice-over designed from a text description (Qwen3-TTS VoiceDesign) or a jingle (ACE-Step 1.5), an instrumental track (ACE-Step 1.5), a reference image or character sheet and five keyframes (FLUX.2 [klein] 4B), five 2.92-second shots with sound (LTX-2 19B distilled), and an ffmpeg script that cuts the shots, mixes the audio and adds the end card. 1280 × 720, 25 fps, 15.45 s each.

| Ad | Idea | Voice | Clip |
|---|---|---|---|
| Lumen | The diffuser from projects 03 and 16 in a calm morning-to-evening spot | Designed voice (EN) | [MP4](video/25_ad_lumen.mp4) |
| Smocza Iskra | A spicy product told through the Wawel Dragon legend | Designed voice (EN) | [MP4](video/25_ad_smocza_iskra.mp4) |
| Ermine Tea | The ermine steps out of *Lady with an Ermine* for a cup of tea | Designed voice (EN) | [MP4](video/25_ad_ermine_tea.mp4) |
| Forest Pals / Leśne Ludki | Three toy figures (fox, bunny, bear) with a sung jingle | Jingle (EN and PL) | [EN](video/25_ad_forest_pals_en.mp4) · [PL](video/25_ad_lesne_ludki_pl.mp4) |

Every end card says "AI-generated · Made in ComfyUI". **Lumen, Smocza Iskra, Ermine Tea and Forest Pals / Leśne Ludki are fictional brands made for this portfolio.** They are not affiliated with any company or product of the same or a similar name. The Wawel Dragon is a public-domain folk legend. The Ermine Tea ad starts from a scan of *Lady with an Ermine* by Leonardo da Vinci (public domain, Wikimedia Commons). It is not affiliated with or endorsed by the National Museum in Kraków, which holds the painting. Qwen3-TTS has no Polish voice, so the Polish version uses only the sung jingle. The models are listed in [MODELS.md](MODELS.md) (FLUX.2 [klein] 4B in Part 1; Qwen3-TTS, ACE-Step 1.5 and LTX-2 in Part 2).

## Part 5: fashion and product

![Packshot to model](pages/29_fashion_packshot_to_model.png)

### 26 · Fashion: packshot to model
A synthetic model in a plain grey t-shirt and leggings, and three original garments shot as e-commerce packshots (coat on a dress form, cardigan as a flat lay, dress on a dress form). FLUX.2 [klein] 4B takes two reference latents, the model and the packshot, and dresses her in the garment. Face, hair, pose and framing stay (face SSIM 0.86–0.91 against the base photo). The cut, buttons, belt and colour carry over (colour difference CIEDE2000 3.3–4.5 on a lit patch). All prompts are mine.

### 27 · One product, four colourways, two scenes
An original leather handbag generated once as a packshot, then recoloured to cognac, olive and cream with the same seed, so the silhouette stays (IoU 0.93–0.99 against the original). The same packshot goes into a café scene, and the coat try-on into an autumn street.

![Colourways](pages/30_product_colourways.png)

### 28 · Quality control: measured, rejected, fixed
What went wrong and what I did about it. The brushed wool of the coat came out smooth; naming the texture in the prompt helped a little, and a close-up of the fabric as a third reference was pasted onto the coat as a patch, so that version was rejected. The gold clasp of the bag turned silver in two colourways (Lab b* 4.2 against 20.8 in the original); asking for gold hardware fixed the cream bag (21.6) and moved the cognac bag to champagne (15.3). The script, the patch coordinates and the numbers are in [`tools/`](tools).

![Quality control](pages/31_quality_control.png)

Two of the graphs are saved as ready-to-use ComfyUI workflows in [`workflows/part5/`](workflows/part5), with a note (in Polish) on how to use them: *packshot to model* (two references) and *product colourways* (one reference). Both were run again from the ComfyUI interface with a new seed before saving. Copy `70_model_base.png`, `71_coat_packshot.png` and `74_bag_packshot.png` from `images/` into `ComfyUI/input/` first. The API version of every Part 5 image is in `workflows/images/` (70–87), and every PNG carries the prompt it was made with.

## What's in this repo

| Where | What you find there |
|---|---|
| [`matthew-flake-portfolio-2026.pdf`](matthew-flake-portfolio-2026.pdf) | The portfolio as one PDF: 31 pages (27 project pages for Parts 1–3, a media index, and the three Part 5 pages). The Part 4 ads are not in the PDF yet; they are in `video/`. |
| [`pages/`](pages) | The same 31 pages as separate PNG files |
| [`images/`](images) | The 34 Part 1 source images, 18 Part 2 stills (35–52), 17 Part 3 stills (53–69), 13 Part 5 images (70–82) and the five Part 5 versions I rejected or replaced (83–87), full resolution, including the three rejected first versions shown on the process page. Part 1 PNGs carry their own workflow; Part 2, 3 and 5 PNGs carry the API-format prompt they were made with. |
| [`video/`](video) | Part 2 clips (`13_`–`17_`, MP4 with sound), Part 3 clips (`24_`, MP4, picture only) and the Part 4 ads (`25_ad_*.mp4`, MP4 with sound) |
| [`audio/`](audio) | Part 2 voice lines and music (MP3) |
| [`gifs/`](gifs) | Short GIF previews of the clips, used in this README |
| [`3d/`](3d) | Part 3 models (GLB): the TRELLIS.2 tank with PBR textures and the Pixal3D diffuser |
| [`workflows/images/`](workflows/images) | One API-format workflow per Part 1 and Part 5 image (prompt, seed, sampler settings). Parts 2 and 3 used the Pixaroma tutorial workflows, which are not included; their PNGs carry the API prompt instead. The Part 4 ad workflows are not in the repository yet. |
| [`workflows/part5/`](workflows/part5) | The two Part 5 workflows in the normal ComfyUI format, with notes: packshot to model, product colourways |
| [`workflows/pages/`](workflows/pages) | The page-layout workflows for pages 1–15 (EmptyImage, LoadImage, ImageScale, TextOverlay, ImageCompositeMasked). Pages 16–28 were laid out with a short Pillow script in the same style |
| [`tools/`](tools) | Part 5 quality check: `qc_part5.py` (face SSIM, garment colour difference, product silhouette IoU, clasp colour), the patch coordinates and the results |
| [`TESTED.md`](TESTED.md) | Hardware, software, measured timings and the test results, including what failed |
| [`MODELS.md`](MODELS.md) | Model files, where to get them, licences |
| [`LICENSE`](LICENSE), [`LICENSE-IMAGES.md`](LICENSE-IMAGES.md) | MIT for the workflow files; CC BY-NC 4.0 for all media, and which model terms still apply |

## Reproducing

1. Download the models listed in [MODELS.md](MODELS.md) into the usual ComfyUI model folders.
2. Workflows that load an image (reference scenes and page layouts) expect the files from `images/` in `ComfyUI/input/`. Copy them there first.
3. Part 1: load a JSON from `workflows/` with *Workflow → Open*, or drag the matching PNG onto the canvas, then queue it. Where I generated a batch of candidates, the workflow ends with `ImageFromBatch` set to the image I picked.
4. Parts 2 and 3: drag the PNG onto the canvas to load the API prompt it was made with. These graphs need the custom nodes and models listed in [TESTED.md](TESTED.md) and [MODELS.md](MODELS.md).
5. Part 4: the ads can be watched in `video/`. Their workflows and the assembly script are not published yet, so they cannot be reproduced from this repository.

Seeds are fixed, but results can still differ slightly between GPUs, drivers and ComfyUI versions.

## Compliance and licences

- **AI labelling:** media files are marked as AI-generated in their metadata, and the Part 4 ads also say so on screen. Do not remove these notes when you share the files.
- **No real people shown:** no living person's face or voice appears in the published media; the only real portrait is the public-domain painting in project 25. The voices in projects 15 and 25 were designed from text descriptions, not cloned. The dance and martial-arts transfers (projects 14 and 24) took only the movement from the tutorials' reference clips, which are not published here.
- **Model licences:** some models used in Parts 2–4 are non-commercial or research-only (see [MODELS.md](MODELS.md)). That is why all media here are CC BY-NC 4.0 and serve as a portfolio and model evaluation, not as assets for commercial use. In client work I use only models whose licence allows it.
- **Third-party material:** the Pixaroma tutorial workflows and the reference motion clips are not included and remain their authors' property.
- **Personal data:** the repository holds no personal data beyond the author's pen name.

## Books

I write about ComfyUI under this pen name. The companion workflow packs are public:

- [**node-by-node**](https://github.com/matthew-flake/node-by-node): *Node by Node. ComfyUI from Your First Image to Your Own Workflow*
- [**from-noise-to-income**](https://github.com/matthew-flake/from-noise-to-income): *From Noise to Income: The ComfyUI Handbook*

## Licence

- Workflow JSON files in `workflows/` and the script in `tools/`: [MIT](LICENSE)
- Images, pages, video, audio, GIFs, 3D models and the PDF: [CC BY-NC 4.0](LICENSE-IMAGES.md)
- The models have their own licences, some of them non-commercial. See [MODELS.md](MODELS.md) before reusing anything commercially.

Part 2 and Part 3 use the free ComfyUI tutorial workflows by [Pixaroma](https://www.youtube.com/@pixaroma). The tutorial workflow files are not included here, and the credit for them goes to Pixaroma. In Part 2 the prompts, inputs and characters are mine. In Part 3 the inputs and characters are mine and most prompts are the tutorials' defaults, as marked on each page. Each Part 2 and Part 3 PNG carries the API-format prompt ComfyUI saved with it (the node settings of the tutorial graph), so you can drag it into ComfyUI. The MP4 and GLB files have no embedded workflow.

The characters, vehicles, house and product are original designs made for this collection. None of them is based on an existing game, brand or franchise.
