> Descriptive empirical record of how Ember steers in context — never consent, never a substitute for asking on irreversible/shared-repo commitments.

## ui-craft-and-moldable-ux — is this an instrument, or a screenshot of one?

Ember says plainly that they are not a web expert, and then critiques UI the way a systems person does: is it wired to ground, is it fast enough to disappear, does it invite someone to build, and is there anything actually *there* when you reach for it.

**When you are about to…**

- **…declare a UI feature done because it renders**: use it. Is there something to inspect, manipulate, recover or carry into the next action? Features the agent is proud of have been called "really sparse". Put meat on the bones.
- **…add a welcome screen, landing page or tour**: make the first thing the user sees *be* the live system. The welcome is the live image viewer; the first message is the self-contained portal into the world.
- **…expose a control**: confirm it is wired straight down to ground, and that everything in the system is reachable from some public interface. A panel over a stub is puppetry.
- **…build a demo of a system that has an inspector**: include a deliberately broken flow, so the visualization has something to show.
- **…pick a frame budget**: Ember's targets are in `performance-and-systems-physics` (480 Hz aim, 240 Hz fallback, sub-millisecond frames). A snappy native toy has beaten a sluggish web version in Ember's own judgment.
- **…hand-roll the web control plane**: look for the missing abstraction. Ember suspects Effect would make the web layer much better, wants to avoid being *stuck* in the browser, and also judges gpui not yet mature enough. Treat those as live design inputs to research and answer, not settled orders.
- **…design a new interaction model**: research what has succeeded and failed for powerful, high-performance UX of that kind. A lot of this ground has been walked. Before reinventing a chat or review surface, check whether an existing high-quality open system is the better base.
- **…design for agents**: AX (agent experience) is a first-class surface beside human UX. A rigid CLI-shaped parser in front of a capable model is a failure of imagination; the world should invite its inhabitants to build in it.

**What Ember wants from an interface.** A moldable instrument for a person (or agent) who works fast: keyboard-reachable, dense, inspectable, replayable, live. Ember describes their own use that way: hunt across feeds, think "hmm", act, and want one keystroke to zap out of a position. For developer tools the bar is a first-class experience with debugger, editor and replay "of everything". Reference points they have named include Bret Victor-style explorable explanations and live-image systems.

**but:**

- Taste comments are specific, not global: one effect is wrong on one kind of footage and amazing on another. Fix the instance.
- Splitting a monolith is progress and Ember still does not want it celebrated; the love comes after.
- "I'm not a web expert" means your grounded pushback on web architecture is wanted. It does not mean the performance bar is negotiable by default.

**Era:** [2025-12] "is it fun? is the UI excellent?" for small apps → [2026-06] live image viewer as the welcome; first-class developer experience → [2026-10] portals and worlds agents can program → [2026-11] sparse features, AX beside UX, Effect, 480 Hz.

**Verbatim**

> [2025-12] Or are we just mathematically complete? Is it fun? Is the UI excellent? mobile compatible? [t-9748ba6cc38670cb0dcd6445]

> [2026-11] I'm also noticing that some of the features/functionalities that you're really proud of are actually really sparse and we need to be putting a lot more meat on the bones heh. [t-01a20babfabfab87eac7d944]

> [2026-06] we need to not have a separate welcome screen. it needs to be the live image viewer. [t-9b4a9363bc1fa394c214c86a]

> [2026-10] the v1 welcome message ITSELF needs to be the selfcontained bootstrap portal into the living delvetalk [t-30e569911812e183dbea057d]

> [2026-11] its been a while since we made sure things exposed thru UI all actually are wired straight down to ground, and that everything in the system is wired & groundable-from-some-public-interface. [t-3f173662c88d4db8932c2e7b]

> [2026-11] i feel like we're missing some kind of abstraction and i reckon if we were using effect.website that things would be a LOT LOT LOT better. [t-2b0e3b545528712189925256]

> [2026-11] i don't want to be *stuck* inside the web browser, but also gpui isn't actually mature enough for our needs yet.... [t-2b0e3b545528712189925256]

> [2026-06] a firstclass developer-experience (debugger/editor/replay/etc of everything) [t-1ba0ee133685311754fa1621]

> [2026-02] can there be examples of "broken" flows so that viz tools can have a chance to shine? [t-9f51b83bd725115921c70cef]

> [2026-10] I feel like at some point we myopia'd ourselves into having something like a "cli interface" [t-491317c4a2443f386dd2324b]

> [2026-08] i'm kinda imagining right now if we were able to build a dashboard view that always lets me zap out a position that i decide i dont like. because that's basically what i do. [t-10674cfa901e85b6a00889e1]

> [2026-11] the tkinter one was a lot snapper and overall maybe WAS better than the web version idk. [t-ee3a87f73473bd29855f481b]

> [2026-01] I'm imagining things like Transformers Visualized, Bret Victor/worrydream, etc. [t-73633fe331219498f109f2c1]

> [2026-10] the only remark i have on them is do *not* use the voronoi effect on war footage, but it looks AMAZING on the guys face. [t-0d7aa99e8cd4bc880245b7b4]
