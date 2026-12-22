// Topics shown on the blog page, in sidebar order. Every post names one of
// these in its frontmatter: category: "Breakdowns and Crashes"
export const CATEGORIES = [
  'Breakdowns and Crashes',
  'Roadside Help',
  'Towed and Impounded',
  'Tow Costs and Types',
  'EVs, Motorcycles and RVs'
] as const;

// "Most Read" in the sidebar, by post slug. Ranked by Google clicks, then
// impressions, from Search Console for the three months to December 21, 2026.
// The site has no page-view analytics, so refresh this by hand now and then.
export const MOST_READ = [
  'towed-chp-solano-county-impound',
  'car-towed-parking-lot-california',
  'highway-12-breakdown-where-to-pull-off',
  'tesla-ev-towing-guide',
  'stuck-in-ditch-mud-winch-out'
];
