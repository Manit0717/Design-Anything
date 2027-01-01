# Web design field guide

## Direction
Distill the brief into a verb, an audience and a credible promise. For a ceramics shop, choose between a macro glaze study with a narrow buying column and a shelf of comparable silhouettes. Choose the shelf for comparison, the study for a single release. Give each image a subject, crop, light direction and mobile focal point. Reserve calm space behind text. Remove decoration and check whether the composition still identifies the brand.

## Page rhythm
Draw the wide and narrow reading orders before coding. Use a twelve-column grid for editorial pages and collapse where the content breaks. Align headlines, captions and controls to shared edges. Let a dense comparison section follow an expansive hero. Repeat one distinctive detail across sections. Avoid repeating identical cards for different kinds of information.
Set body copy around 55–75 characters per line. Try a display scale of clamp(2.5rem, 7vw, 7rem). Check long names and zoom before locking it. Use tabular numerals where values change. Test actual font loading and fallback metrics.

## Interface
Map background, text, emphasis, focus and error to semantic tokens. Check normal text at 4.5 to 1 and large text and meaningful control outlines at 3 to 1 against their actual backgrounds. Add symbols or words to color states. Aim for 44 CSS pixel touch targets. Preserve visible focus. Use native elements and a sensible DOM order.
For each form, cover empty, invalid, pending, successful and failed states. Preserve input on retry. Associate errors with fields. Disable duplicate submission during a request. Restore focus after closing overlays. Never fabricate customer counts, reviews or scarcity.

## Motion
Describe trigger, start, end, interruption and reduced-motion behavior for every transition. Use CSS for small state changes, Motion for React presence and shared layout, or GSAP for coordinated timelines after checking terms. Give each property one animator. Start around 150 ms for feedback and 350 ms for a panel. Test rapid reversal halfway through. Prevent hidden outgoing panels from taking focus. Keep scrolling native.
For scroll storytelling, measure section start and travel after fonts settle. Clamp progress to 0–1. Recalculate on resize. Map progress to a single readable sequence. In reduced motion show a representative frame with all text available. Provide pause for continuous movement. Release listeners and animation contexts on unmount.

## Build
Trace the main route from data through layout to controls. Keep static content server-rendered where practical. Isolate interactive islands. Separate scene state from purchase or navigation state. Use custom properties for theme values and typed props for variant contracts. Prefer the project's existing accessible primitives. Reserve media dimensions and supply responsive images. Prioritize the hero image and defer below-fold media. Provide a meaningful title, language, description, heading hierarchy and crawlable links.

## Review
Capture 360, 768 and 1440 pixel widths plus landscape. Check cropped faces, clipped type, sticky bars and end-of-page whitespace. Repeat at 200% zoom. Tab through in both directions, activate controls, dismiss dialogs and test a screen reader. Block optional media and throttle the network. Test a failed API call and a second attempt. Check a production build. Measure LCP, INP and CLS in the field when available. Target p75 within 2.5 s, 200 ms and 0.1 respectively. Record lab results separately.
When debugging, reproduce once, isolate the smallest failing state, change one cause and add a regression check. Rank defects by blocked tasks, accessibility, performance and polish. Recheck the primary path after visual edits.
