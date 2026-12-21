// config.js: project settings.
//   duration: the video's length in seconds.
//   bpm:      the rhythm that bounces, dances and pulse() follow. Clawd always moves to some beat; if the video has music,
//             set this to the song's tempo, and set offset to the time in seconds of its first downbeat.
//   w, h:     frame size (default 1920×1080).
// VIDEOS holds the named videos: open studio.html?video=<name>, or render with --video=<name>. No name = the demo.
const VIDEOS = {
  doom1: { duration: 36.6, bpm: 120, offset: 0, w: 1080, h: 1920 },   // reel: "Doom replaced everything"
  doom2: { duration: 38.6, bpm: 120, offset: 0, w: 1080, h: 1920 },   // reel: "Tony Stark, twice"
  doom3: { duration: 43, bpm: 120, offset: 0, w: 1080, h: 1920 },     // reel: "Red Hulks riding dinosaurs"
};
const VIDEO = new URLSearchParams(location.search).get('video');
const PROJECT = { duration: 11, bpm: 120, offset: 0, w: 1920, h: 1080, ...VIDEOS[VIDEO] };
