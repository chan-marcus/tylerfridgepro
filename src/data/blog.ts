// Topics shown on the blog page, in sidebar order. Every post names one of
// these in its frontmatter: category: "Coolers, Cases and Freezers"
export const CATEGORIES = [
  'Coolers, Cases and Freezers',
  'Walk-Ins',
  'Ice Machines',
  'Emergencies and Weather',
  'Upkeep and Replacement'
] as const;

// "Most Read" in the sidebar, by post slug. Ranked by Google clicks, then
// impressions, from Search Console for the three months to December 21, 2026.
// The site has no page-view analytics, so refresh this by hand now and then.
export const MOST_READ = [
  'commercial-cooler-making-noise',
  'commercial-cooler-running-nonstop',
  'display-case-fogging-sweating',
  'prep-table-not-cold',
  'reach-in-cooler-not-holding-temperature'
];
