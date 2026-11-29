# Sticky Town – daily morning run (YouTube + Instagram via Metricool)

Two videos a day. Facts (09:00) and the weekly suspense series (17:00) are built every Saturday night
together with the user, not here.

| Slot | Video | Playlist (YouTube) |
|---|---|---|
| 13:00 | Growing the Town (3D, `episodes/town3d_daily.py`) | Sticky Town: Growing the Town `PLSWL8NASLy1A` |
| 21:00 | Sticky Town Stories (2D twist, ~40s, new episode file each day) | Sticky Town Stories `PLAhNFetTKVZA` |

## Steps
1. **Count.** Windsor `youtube` → `subscriber_count` (force_refresh). residents = subscribers − 7 (baseline in
   `state/town3d.json`), never below 0.
2. **Names.** Windsor `youtube` comments since the last run (`comment_author`, `comment_text`, `comment_published_at`).
   A commenter who asks for a house / writes their name gets the oldest unnamed resident renamed to their
   channel name (`comment_author`), first come first served. Never more named houses than residents.
3. **State.** Append today's row to `days` (day = previous day + 1, date, subscribers, residents). Add new
   resident rows (`name: null`, `joined_day: today`) up to the residents count. If residents dropped, remove
   the newest unnamed ones first.
4. **Growth episode.** `cd pipeline && PYTHONPATH=../episodes:. STICKY_STATE=../state/town3d.json python town3d.py town3d_daily /tmp/ss/out/town3d_dayN.mp4`.
   Check 3-4 preview frames first (pass a frame list as 3rd arg).
5. **Twist story.** Pick a random named resident with `story_told: false` (Henry if none). Write
   `episodes/town_story_<name>.py` in the style of `town_story_crazy101.py`: regular 2D stickman, ~40s,
   closed story with a kind twist (never at the resident's expense), ends with "Follow Sticky Town and comment
   your name...". Render with `render.py`. Mark `story_told: true`.
6. **Publish.** Copy both mp4 to `videos/`, commit, push. Media URL:
   `https://raw.githubusercontent.com/yarinedri/stickyStory/main/videos/<file>.mp4`.
7. **Schedule (Metricool, brand 8444808, Asia/Jerusalem).** Today 13:00 growth, 21:00 story.
   YouTube: type short, madeForKids false, isAiGeneratedContent true. Instagram: REEL, isAiGenerated true.
   First comment: "Comment your name to move in! 🏡".
8. **Playlists.** After the videos go live (next run), add yesterday's videos to their playlists with Windsor
   `add_video_to_playlist` (find ids by title in Windsor `video_title`).
9. **Log** in `state/log.json`. Never post to Facebook. Never invent subscriber numbers or names.
