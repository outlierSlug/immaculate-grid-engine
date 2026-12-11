import { DISCORD_INVITE_URL } from '../config/links';

// Hand-curated, player-facing log of launches and notable post-launch
// changes (new games, data fixes that change what shows up as an answer)
// - NOT auto-generated from git history, which is full of internal
// refactor/cleanup language a player has no reason to see. Keep entries
// terse and about what a player would actually notice; routine polish/bug
// fixes that don't change the answer key or add a game don't belong here.
// Newest first.
export interface ChangelogEntry {
  date: string; // yyyy-mm-dd, local calendar date (see utils/dateIso.ts)
  text: string;
  // Optional - if set, `link.text` must appear verbatim inside `text`;
  // HelpModal renders that substring as a link to `link.url` instead of
  // plain text. Rare (most entries need no link at all), so this stays a
  // simple exact-substring split rather than real markdown parsing.
  link?: { text: string; url: string };
}

export const CHANGELOG: ChangelogEntry[] = [
  { date: '2026-12-11', text: 'Added Evo Archer Queen to Clash Royale.' },
  { date: '2026-12-07', text: 'Added Barbarian King to Clash Royale.' },
  { date: '2026-12-04', text: 'Added Thunder Frogs to Brawl Stars.' },
  { date: '2026-11-28', text: 'The Collection page can now be sorted by name, date collected, copies or release, in either order.' },
  { date: '2026-11-11', text: 'Added Aeon ★ Aha to Honkai: Star Rail (Version 4.7).' },
  { date: '2026-11-10', text: 'Added Evo Mirror to Clash Royale.' },
  { date: '2026-11-07', text: 'Added Evo Giant to Clash Royale.' },
  { date: '2026-11-04', text: 'Added Mitya and Valeriy to Genshin Impact (Version 7.2).' },
  { date: '2026-11-03', text: 'Added Vince to Brawl Stars.' },
  { date: '2026-10-06', text: 'Added Evo Electro Giant and Hero Electro Wizard to Clash Royale.' },
  { date: '2026-10-01', text: 'Added Cosmo to Brawl Stars.' },
  { date: '2026-09-28', text: 'Added Pearl to Honkai: Star Rail (Version 4.6).' },
  {
    date: '2026-09-22',
    text: 'The Archive moved out of the top menu. Open it with the Archive button next to the puzzle title, or from your profile.',
  },
  { date: '2026-09-22', text: 'Added Vesna and Vodyanitsa to Genshin Impact (Version 7.1).' },
  {
    date: '2026-09-18',
    text: 'GachaGrid was unavailable for about six hours from 6:00pm to midnight on 2026-09-18 due to a database outage. Service has since been fully restored.',
  },
  { date: '2026-09-16', text: 'Added Collection feature.' },
  {
    date: '2026-09-05',
    text: 'Created the GachaGrid Discord server.',
    link: { text: 'GachaGrid Discord', url: DISCORD_INVITE_URL },
  },
  { date: '2026-08-26', text: 'Added Honkai: Star Rail.' },
  { date: '2026-08-25', text: 'Added Clash Royale.' },
  { date: '2026-08-24', text: 'Launch date! GachaGrid went live with Genshin Impact and Brawl Stars.' },
];
