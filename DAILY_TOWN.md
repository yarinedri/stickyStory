# Sticky Town – daily morning run (separate YouTube and Instagram towns, via Metricool)

From 2026-12-03 each platform has its OWN town and its own videos. Never post a YouTube-town video to
Instagram or an Instagram-town video to YouTube. Facts (09:00) and the weekly suspense series are built every
Saturday night together with the user, not here. The "Henry race" (Instagram Henry vs YouTube Henry) is a
separate task (Mon + Thu, 17:00, YouTube only).

| Platform | State file | Count source | Names source | Files | Slots |
|---|---|---|---|---|---|
| YouTube | `state/town3d.json` (baseline 7) | Windsor `youtube` `subscriber_count` (force_refresh); fallback Metricool `YTEV01` | Windsor `youtube` comments (`comment_author`, `comment_text`, `comment_published_at`) | `town3d_dayN.mp4`, `town_story_<name>.mp4` | 13:00 growth, 21:00 story — provider youtube only |
| Instagram | `state/town3d_ig.json` (baseline 0) | Live number on instagram.com/stickystory8008 via Claude in Chrome (fallback Metricool `IGEV01`, lags ~1 day) | Reel comments read in Chrome (`/p/<code>/` page text), read-only | `town3d_ig_dayN.mp4`, `town_story_ig_<name>.mp4` | 13:30 growth, 21:30 story — provider instagram only |

YouTube playlists (add every new upload to exactly one, via Windsor `add_video_to_playlist`, account 126698):
Henry / Sticky Town growth, milestones, stranger, Henry race → `PLSWL8NASLy1A`; resident stories → `PLAhNFetTKVZA`;
facts (09:00) → `PLDEdCLDg-9-s`; the series (17:00, all series, oldest first) → `PLDBsw2rlGz44` (created 2026-12-09).

## Steps (run them for YouTube first, then for Instagram, with that platform's state file)
1. **Count.** residents = followers − baseline, never below 0. Never invent numbers.
2. **Names.** Comments on that platform since `last_comment_checked`. A commenter who asks for a house / writes
   their name gets the oldest unnamed resident renamed to their username, first come first served. Never more
   named houses than residents. Instagram: house name = the name they wrote (username if the name is taken); if Chrome
   is not connected, skip names (new houses stay mystery neighbors) and tell the user.
3. **State.** Append today's row to `days` (day = previous day + 1, date, subscribers, residents). Add new
   resident rows (`name: null`, `joined_day: today`) up to the residents count. If residents dropped, remove
   the newest unnamed ones first. Update `last_comment_checked`.
4. **Growth episode.** From `pipeline`: `$env:PYTHONPATH="..\episodes;."; $env:STICKY_STATE="..\state\<state file>"; ..\.venv\Scripts\python.exe town3d.py town3d_daily E:\tmp\ss\out\<file>.mp4 [frames]`.
   Check 3-4 preview frames first. If many unnamed "?" labels pile up at the frame edges, limit the welcome
   labels to the named ones.
5. **Twist story.** Pick a random named resident of THAT town with `story_told: false` (Henry if none). Write
   `episodes/town_story_<name>.py` (Instagram: `town_story_ig_<name>.py`) in the style of
   `town_story_crazy101.py`: regular 2D stickman, ~40s, closed story with a kind twist (never at the resident's
   expense), ends with "Follow Sticky Town and comment your name...". Render with `render.py`. Mark `story_told: true`.
6. **Publish.** Copy all mp4 to `videos/`, commit, push. Media URL:
   `https://raw.githubusercontent.com/yarinedri/stickyStory/main/videos/<file>.mp4`.
7. **Schedule (Metricool, brand 8444808, Asia/Jerusalem).** One provider per post.
   YouTube: type short, madeForKids false, isAiGeneratedContent true, category FILM_ANIMATION.
   Instagram: REEL, showReelOnFeed true, isAiGenerated true. First comment: "Comment your name to move in! 🏡".
8. **Playlists.** Add yesterday's YouTube videos to their playlists with Windsor `add_video_to_playlist`.
9. **Log** in `state/log.json`. Never post to Facebook. Never invent subscriber numbers or names.

## Buildings (goals)
Reached goals are real 3D buildings in the map (shader `park()` / `school()`, set by `build` in the scene), not
holograms. When a town crosses a goal for the first time, also make a milestone video:
`$env:MILESTONE="park|school"; ... town3d.py town3d_milestone E:\tmp\ss\out\town3d[_ig]_milestone_<kind>.mp4`
(it refuses to run if the follower count has not really reached the goal). YouTube: add `$env:RIVAL_STATE="..state	own3d_ig.json"` for the "let's beat Instagram" scoreboard. Town hall, downtown and stadium are
still holograms: build them in the shader before the town reaches 250.
