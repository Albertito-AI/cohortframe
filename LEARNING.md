# The video plays. Can the editor reach the controls?

**CohortFrame · A 12-minute lesson in checking a visual interface.** Use the [0.2 release record](docs/RELEASE_0_2.md) and [browser test](tests/browser_acceptance.cjs). The measurements below come from scripted checks of the installed composer.

A team renders a 12-second video at 24 frames per second. The file contains 288 frames. A colleague concludes that the mobile editor is ready. What evidence is missing?

## Reconstruct the problem

The frame count is consistent with the requested duration. The browser has a different task. It must fit the editing controls into the space available.

The documented diagnostic run found a 616-pixel scene panel on a 390-pixel page. The difference is 226 pixels before allowing for any margins. A later screenshot review found another problem. The timeline controls overlapped the preview note.

The test now checks two separate conditions.

- The page's scrollable width must fit the viewport.
- The lowest edge of any timeline button must stay at or above the top of the preview note.

The 11 November 2026 record reports a successful Chromium run at 1,440 × 1,000 and 390 × 844 pixels. It also records the earlier local browser startup failure. A browser that fails before loading the page supplies no layout observation.

## Practise with a new screen

These measurements are invented for the exercise. A viewport is 412 pixels wide, the document is 412 pixels wide, the lowest button ends at vertical position 628 and the note begins at 620. Coordinates increase downwards.

1. Which of the two checks passes?
2. If the note moves down eight pixels, what will the overlap check report?
3. Give one remaining question for a person using the editor.

<details>
<summary>Compare your diagnosis</summary>

Width passes. The button extends eight pixels below the note's top edge. Moving the note to 628 brings the edges level, so the overlap check passes. The test allows equality. A user could still struggle to read the note or operate the timeline with a keyboard.

</details>

A useful handover records the exact revision, browser, dimensions, failed condition and screenshot. The [architecture guide](docs/ARCHITECTURE.md) explains the separation between the composer and the renderer. These checks leave live-site behaviour, accessibility and independent user experience open.
