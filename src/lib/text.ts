// Split a short title or blurb into sentences so each can sit on its own line.
// Two sentences sharing a short line wrap badly; one per line reads cleanly.
// A closing aside in brackets stays with the sentence before it.
export function sentences(text: string): string[] {
  return text.split(/(?<=[.?!]["')]?)\s+(?=[^(])/).filter(Boolean);
}
