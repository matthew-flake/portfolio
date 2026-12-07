# Portfolio 2026

Selected work by **Matthew Flake**, made in **ComfyUI**.

- **Part 1 (projects 01–12):** still images, generated and laid out on a single local machine with an 8 GB GPU, core nodes only. The page layout is a ComfyUI workflow too.
- **Part 2 (projects 13–19):** motion, sound and model comparisons, generated on one rented NVIDIA A40 (48 GB) on RunPod, with custom nodes. The heroes are the same characters and products as in Part 1.

📄 **[Download the PDF](matthew-flake-portfolio-2026.pdf)** (22 pages, 1920 × 1080)

![Cover](pages/01_cover.png)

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
Fergus gets a voice designed from a text description (Qwen3-TTS VoiceDesign), then Wan InfiniteTalk lip-syncs his portrait from the expression sheet. Nova gets her own designed voice for a two-character dialogue. [Talking clip](video/15_fergus_talk.mp4) · [Voice](audio/15_fergus_voice_design.mp3) · [Dialogue](audio/15_fergus_nova_dialogue.mp3) · [Courier line](video/15_courier_talk.mp4)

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
Similar game-ad briefs through eight image models (SD 1.5, Z-Image fp8/GGUF, FLUX.1 and Qwen-Image in Nunchaku 4-bit, FLUX.2 [klein] 4B/9B) and four upscalers, with measured A40 times.

![Models and upscalers](pages/22_models_upscale.png)

## What's in this repo

| Folder | Contents |
|---|---|
| [`images/`](images) | The 34 Part 1 source images and 18 Part 2 stills (35–52), full resolution, including the three rejected first versions shown on the process page. Each PNG carries its own workflow, so you can drag it into ComfyUI. |
| [`workflows/images/`](workflows/images) | One API-format workflow per image (prompt, seed, sampler settings) |
| [`workflows/pages/`](workflows/pages) | The page-layout workflows (EmptyImage, LoadImage, ImageScale, TextOverlay, ImageCompositeMasked) |
| [`pages/`](pages) | The fifteen finished pages |
| [`video/`](video), [`audio/`](audio), [`gifs/`](gifs) | Part 2 clips (MP4 with sound), voice lines and music (MP3), GIF previews |
| [`TESTED.md`](TESTED.md) | Hardware, software and measured timings |
| [`MODELS.md`](MODELS.md) | Model files, where to get them, licences |

## Reproducing

1. Download the models listed in [MODELS.md](MODELS.md) into the usual ComfyUI model folders.
2. Workflows that load an image (reference scenes and page layouts) expect the files from `images/` in `ComfyUI/input/`. Copy them there first.
3. Load a JSON from `workflows/` with *Workflow → Open*, or drag the matching PNG onto the canvas, then queue it. Where I generated a batch of candidates, the workflow ends with `ImageFromBatch` set to the image I picked.

Seeds are fixed, but results can still differ slightly between GPUs, drivers and ComfyUI versions.

## Books

I write about ComfyUI under this pen name. The companion workflow packs are public:

- [**node-by-node**](https://github.com/matthew-flake/node-by-node): *Node by Node. ComfyUI from Your First Image to Your Own Workflow*
- [**from-noise-to-income**](https://github.com/matthew-flake/from-noise-to-income): *From Noise to Income: The ComfyUI Handbook*

## Licence

- Workflow JSON files: [MIT](LICENSE)
- Images, pages and PDF: [CC BY-NC 4.0](LICENSE-IMAGES.md)

Part 2 workflows are adapted from the free ComfyUI tutorial workflows by [Pixaroma](https://www.youtube.com/@pixaroma); the prompts, inputs and characters are mine. Each Part 2 PNG carries its API-format prompt, so you can drag it into ComfyUI. The MP4 files have no embedded workflow.

The characters, vehicles, house and product are original designs made for this collection. None of them is based on an existing game, brand or franchise.
