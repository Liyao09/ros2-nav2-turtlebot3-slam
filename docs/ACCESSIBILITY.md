# Accessibility

How this project tries to be usable by everyone, and how to report barriers. This is a documentation-first research repository; most content is Markdown on GitHub.

## Documentation

- Use real heading structure (one # title, then ##, ### in order) so screen readers and outlines work.
- Write descriptive link text ("evaluation protocol"), not "click here" or bare URLs where avoidable.
- Give every image meaningful alt text; describe diagrams in words too (see docs/ARCHITECTURE_DIAGRAM.md, which pairs Mermaid with text).
- Do not rely on color alone in figures: add labels, markers, or line styles, and check contrast (docs/FIGURES.md).
- Keep tables simple with a header row; avoid merged cells and layout tables.
- Prefer plain language, define acronyms at first use (docs/GLOSSARY.md), and state units (SI, with a space: 1.5 m/s).

## Video and media

- Demo videos should have captions or a transcript, and narration should describe what is on screen (docs/DEMO_SCRIPT.md).
- Avoid flashing content; keep motion purposeful.
- Provide a text summary of results shown in video, so the information is not video-only.

## Code and tooling (future)

- Command-line tools should not require a mouse or color output to be usable; keep text output meaningful.
- Visualizations (RViz/Gazebo) are inherently visual; document key states in text logs so results can be checked without the GUI (docs/DATA.md).

## Reporting barriers

If something here is hard to access - a document, figure, video, or instruction - open an issue describing the barrier and what format would help, or contact @Liyao09 on GitHub. Accessibility fixes are welcome contributions (docs/COMMUNITY.md).

## Known limitations

- The demo video may not yet have captions; a script/transcript is planned with docs/DEMO_SCRIPT.md.
- Upstream tools (Gazebo, RViz, GitHub) have their own accessibility characteristics outside this project's control.
