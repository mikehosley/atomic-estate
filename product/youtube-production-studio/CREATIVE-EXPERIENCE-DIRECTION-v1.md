# YouTube Production Studio — Creative Experience Direction

**Status:** Experience direction v1.0  
**Applies to:** Studio home, projects, research, scripting, storyboards, voice, edit, review and publishing.  
**Design principle:** One creative journey, one production floor, one coherent identity.

## 1. Product promise

The Studio is where a creative idea becomes a finished, rights-cleared, quality-checked production. It must feel like a place to make things—not a control panel for managing chores.

The interface should communicate three things immediately:
1. **What can I make here?** A clear invitation to start a project, continue a production or explore the asset library.
2. **Where is my work?** Every project has a visible stage, next action, owner and current preview.
3. **What can the system take off my hands?** Research, source discovery, transcription, first-pass storyboards, voice preparation, assembly and QA are presented as assistive capabilities with review points—not opaque automation.

## 2. Creative identity

### Visual character
- Cinematic, editorial and tactile; closer to a contemporary independent film studio than a corporate SaaS dashboard.
- Dark graphite/ink working canvas with warm paper/ivory surfaces for scripts, notes and reading.
- Restrained amber/copper for focus and progress; a single cool accent for selected or active tools.
- Large, confident project artwork and video frames. Use real production imagery and generated project thumbnails rather than decorative gradients everywhere.
- Strong typographic hierarchy: expressive editorial display face for project titles; highly legible sans-serif for controls and dense information; monospaced details only for technical metadata.

### Avoid
- Generic purple/blue AI gradients, rows of identical cards, excessive rounded rectangles, tiny grey labels, empty KPI dashboards, and feature grids that make every tool appear equally important.
- Making the user navigate a separate application for every production stage.
- Showing machine internals, model names or pipeline jargon as the primary creative interface.

## 3. Information architecture

Use one persistent Studio shell with five destinations:

1. **Home / The Floor** — continue working, start something, see the production board, recent cuts and team activity.
2. **Projects** — all productions, organized by status, series, channel and campaign.
3. **Discover** — Substrate Miner, research collections, reference assets, rights and provenance.
4. **Library** — reusable footage, illustrations, audio, voices, music, templates, scripts and cleared source packs.
5. **Insights** — audience response, production throughput, cost/time per finished minute, QA outcomes and learning/engagement signals.

Inside a project, use a continuous production workspace rather than separate mini-apps:
**Brief → Research → Story → Script → Storyboard → Voice & Sound → Edit → Review → Publish**.

The stages are connected, navigable and resumable. A project can move backwards without losing provenance or review history. Show the next useful action, not a wall of workflow buttons.

## 4. Home screen: The Floor

The first screen should have a strong editorial hero:
- Greeting/brand line: **Make something worth watching.**
- Primary action: **Create a production**.
- Secondary action: **Explore the library**.
- A featured “Pick up where you left off” project with a large visual thumbnail, current stage, progress and one clear continue action.

Below the hero:
- **Production board:** compact columns for Ideas, In Development, In Production, In Review and Published. Show only a few representative projects and a count; open the full board on demand.
- **Creative prompts:** optional briefs, source discoveries and unfinished ideas. Never auto-fill the workspace with generic AI suggestions.
- **Recent work:** horizontal visual shelf of cuts, storyboards and published episodes.
- **Studio pulse:** a quiet, useful summary of active jobs, review requests and blocked work. No vanity metrics.

## 5. Project workspace

Every project gets:
- A persistent title, cover image, series/channel, owner/collaborators and status.
- A horizontal stage rail showing completed, active, waiting and blocked stages.
- A large central canvas whose content changes with the selected stage.
- A right-side context panel for notes, assets, decisions, provenance and AI assistance.
- A bottom activity/history stream showing who changed what, approvals and production events.

The workspace must preserve creative focus. Collapse secondary metadata by default. Keep the preview/canvas dominant.

## 6. Make the tools feel like one studio

### Discover / Substrate Miner
Present research as a visual discovery desk: topic brief, source collections, work/copy comparison, preview pages, rights confidence and acquisition history. Make the wider catalogue graph visible—related collections, editions, repositories and leads. Distinguish **research reference**, **quarantined candidate** and **production-cleared asset** clearly. Never let a beautiful interface imply that uncertain rights are cleared.

### Story and script
Use an editorial writing surface with scene cards, source citations, atom/objective references and inline collaboration. Let creators move between outline, script and storyboard without exporting and re-importing files.

### Storyboard
A visual wall of scenes with frame, narration, on-screen text, duration, source assets and status. Drag/reorder scenes; maintain a readable shot list view for production details.

### Voice and sound
Show the script beside takes, pronunciation notes, timing and waveform. Let creators audition approved voices and compare takes. Keep learner PII and restricted recordings outside shared production asset pools.

### Edit and assemble
Make the preview the focal point. Provide a scene/timeline view, asset tray and render versions. Technical controls can expand when needed; do not overwhelm new creators with codec and model settings.

### Review and publish
Use a clear review room: video preview, timestamped comments, captions, audio checks, rights checklist, math/factual checks where relevant, approvals and release package. Publication is an explicit gated action.

## 7. Creative collaboration

- Projects support creator, editor, researcher, voice talent, reviewer and publisher responsibilities.
- Notes and comments attach to scenes, script passages, assets or timestamps—not just a generic chat stream.
- Show presence and recent contributions without turning the interface into social media.
- Provide a safe sandbox for experimentation; distinguish drafts from approved production assets.
- Make handoff obvious: what is ready, what is needed, who owns the next step and when it is due.

## 8. Intelligent assistance

PyTorch and other models should appear as helpful studio capabilities, not as the product identity:
- Find relevant cleared source assets and related research.
- Suggest story structures, scene sequences and visual matches.
- Detect missing explanations, prerequisite gaps, inconsistent terminology and weak transitions.
- Generate draft captions/transcripts and align narration to scenes.
- Flag audio/video defects, missing shots and inconsistent branding.
- Explain every suggestion and provide accept, edit, dismiss and compare actions.

Model output is always a proposal. It cannot silently alter canonical Atoms, rights status, mathematical truth, learner-safety decisions or publication approvals.

## 9. Design tokens and interaction rules

- **Canvas:** near-black graphite; content surfaces alternate between charcoal and warm off-white according to task.
- **Accent:** muted amber/copper for primary creative actions and active progress; cool teal/blue only for informational states.
- **Status:** use consistent labels and icons for Draft, In progress, Needs review, Blocked, Cleared and Published. Never use color alone.
- **Spacing:** generous outer margins, strong section rhythm, compact controls only where density is necessary.
- **Cards:** image-led and editorial; avoid a card for every data object.
- **Motion:** subtle transitions for stage changes, preview loading and drag/reorder. Respect reduced-motion preferences.
- **Responsive:** desktop-first production canvas, but mobile must support review, comments, approvals and project status.
- **Accessibility:** keyboard navigation, visible focus, sufficient contrast, captions, transcripts and non-color status cues.

## 10. Success criteria

The redesign is successful when a first-time creator can:
- Understand the Studio's purpose and start a project without instruction.
- Find an existing project and identify its next action in seconds.
- Move from research to script to storyboard without losing context.
- Distinguish cleared assets from unreviewed candidates.
- Give actionable feedback directly on the work.
- See what automation did and retain control over every consequential decision.

Measure task completion time, abandoned project starts, stage handoff delays, review cycles, production cost per finished minute and creator satisfaction. The interface must make production simpler without weakening evidence, rights or quality controls.
