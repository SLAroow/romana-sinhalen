# Visuals run progress (2027-01-01)
Batch structure: Batch A = Lessons 1-3, Batch B = Lessons 4-6. Each batch mobile-checked (390px + 360px) before the next; work saved to disk in index.html after each stage so a timeout does not waste completed work.
- Batch A (greetings, work+scară, shop): visuals applied, checks pass (scene images load, vocab cards 6/7/6, voice plays, overflow 0 at 390px).
- Batch B (doctor, travel+stație de autobuz, family+școală): visuals applied, checks pass (cards 6/7/7, voice plays, overflow 0 at 390px).
- 360px overflow was 1px; fixed with overflow-x:hidden; final all-6-lessons open check at 360px: all open, overflow 0, no JS errors.
- Full Lesson 1 playthrough: complete, +15 XP.
- Audio: 128 embedded clips (3 new Piper clips: scară, școală, stație de autobuz); offline fallback chain unchanged.
- Images: 26 original generated photos embedded as WebP data URIs; abstract words use icon tiles.
- GitHub push + Pages status: see final report / commit history.
