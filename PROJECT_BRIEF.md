# Project 2: Ambient Display (brief)

Full text of "TDF PhysComp Project 2 Brief - Ambient Display" (Google Doc linked in class 23, slide 20; https://docs.google.com/document/d/1wQOCI6CeCQPkwjnwaBbdJw8yfdFQTMGB2vDBeRGBmTQ/edit), copied Nov 27, 2026. Cite as [B-AD].

> **Dates for this rotation** (the brief's "Tuesday October 13th" is from the first rotation): working prototype demo **Thu Dec 3** [C24]; critique with guests and the public at the **Jacobs Design Showcase, Tue Dec 8**, Jacobs 310, 12:00 to 3:30 pm, arrive at 11:00 to set up [C25]; documentation due on bCourses **Tue Dec 15** [C24, C25].

---

## Ambient Display

Create an **ambient device** that presents and **communicates information** through changes in form, movement, sound, color, or light in a subtle and aesthetically pleasing way, using API calls to pull information from the real world to drive your ambient display. This project may be completed using groups of two.

## Technical requirements

- **Hardware:** ESP32 microcontroller
- **Input:** Data retrieved through webAPI calls
- **Output:** Observable change in form, movement, sound, color, or light
- **Interaction:** Translate data into an observable output (**no** display screens)

## Deliverables

### 1. Working Ambient Display (presented during class critique)
- Must function reliably
- Must employ webAPI calls that work as intended
- Relationship between data and output must be intelligible
- Must be finished and presentable: think "**museum quality**"

### 2. Documentation and media (submitted on bCourses individually)

**Short demo video.** A concise video (30 to 90 seconds) of the *working* prototype in action, filmed against a neutral background for clarity. Your video should include proof that your API calls are working as intended.

**Project files** (Google Drive folder or individual file uploads):
- Code files: all relevant Arduino sketches (.ino files) and/or scripts.
- Fabrication files: CAD, 3D models, laser cutting files, etc.

**Process documentation.** Document your project process on any platform or format of your choice (e.g. PDF, Google Doc, FigJam board, Notion doc, GitHub). If you submit a link to an external platform, make sure we have viewing access. Your documentation should include:
- Multiple dated design journal entries: at least two per calendar week (1 fabrication, 1 microelectronics).
- Text and images: process photos, sketches (hand-drawn or digital), code snippets, or other visuals that demonstrate iterations of your work.
- At least one diagrammatic analysis of a system that shows *how the system works* rather than *what it looks like*.
  - Acceptable: circuit schematics, flowcharts of system inputs/outputs, sequence diagrams, system architecture maps, etc.
  - Not acceptable: concept sketches, Fritzing diagrams ("we're more advanced now!").

Focus on clearly showing your thinking, experimentation, and how your project evolved over time.

**Portfolio pages.** Create a set of polished pages describing your project that could go directly into your design portfolio. Imagine you are in an interview and want to walk someone through the project step by step. Keep it **concise but impactful**: just enough words to explain the key ideas, with visuals carrying most of the weight. Your PDF should clearly convey:
- **Concept and context:** at least 1 page describing your project idea, goals, and context (why did you make this project, what were your goals; what did you make, what was your inspiration).
- **Process and iteration:** at least 1 page documenting your design process, experiments, and iterations.
- **Final prototype, outcome, and reflections:** at least 1 page showing your completed prototype and describing the results (image(s) of the final product; what was the result, did it work; what did you learn, what would you do differently).
- **Photos:** at least one high-quality photograph (hero shot) of your prototype with a neutral background, and multiple photographs of in-progress work within these pages.

Optional (recommended): links to additional resources, such as code and CAD/modeling files; an embedded link to your prototype demo video.

Focus on clarity, organization, and visual presentation, so that someone unfamiliar with your project can quickly understand what you made, how you made it, and why it matters.

---

## How this project meets it (Nov 27 status)

| Requirement | Plan |
|---|---|
| ESP32, webAPI input | Feather V2, https every 60 s: iNaturalist observations per minute, worldwide (DECISIONS 010) |
| Observable output, no screens | Mechanical diagonal wave of 16 pins; the data sets its speed (slow, okay, FAST) |
| Intelligible data-to-output link | Three clearly different speeds; explain the mapping on a small card at the showcase |
| Museum quality | Enclosure and finish Dec 4 to 7; pin colour-gradient wrap |
| Demo video with **proof the API works** | Film the box plus the serial monitor (or a phone showing the API value) as the speed changes |
| Code and CAD files | `src/`, `cad/` (Fusion "Wave Box", `cad/wave_box.f3d`, print files) |
| Two journal entries a week | W7 E1 (Dec 1) and W7 E2 (Dec 3), fed from `docs/PROCESS_LOG.md` |
| Diagrammatic analysis | A system diagram (API to ESP32 to A4988 to stepper to gears to cams to pins) and/or the wiring schematic; **not** Fritzing |
| Portfolio pages PDF | Concept and context, process and iteration, final and reflections, hero shot on a neutral background |

## Open questions for the human
- Solo or a group of two?
- Final data source: decided, iNaturalist (DECISIONS 010).
