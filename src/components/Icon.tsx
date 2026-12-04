import tokens from '../../kaunta-handoff/design/tokens.json';
import { messages } from '../lib/i18n';

const extra = {
  // The "Over" shift result, as drawn in ShiftClose.dc.html.
  'arrow-up-circle': 'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0z M12 16V8 M8.5 11.5L12 8l3.5 3.5',
  more: 'M12 5h.01 M12 12h.01 M12 19h.01',
  // Controls drawn inline in the screen designs (Login.dc.html, Sell.dc.html).
  'chevron-left': 'M15 18l-6-6 6-6',
  'chevron-down': 'M6 9l6 6 6-6',
  'chevron-up': 'M6 15l6-6 6 6',
  close: 'M18 6L6 18 M6 6l12 12',
  minus: 'M5 12h14',
  plus: 'M12 5v14 M5 12h14',
  check: 'M20 6L9 17l-5-5',
  list: 'M4 6h16M4 12h16M4 18h10',
  // Notifications (the sign-in prompt).
  bell: 'M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9 M13.73 21a2 2 0 0 1-3.46 0',
  // A nickname on an open order.
  pencil: 'M12 20h9 M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4z',
  // Pick another day (Today, Reconcile).
  calendar: 'M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z M3 10h18 M8 3v4 M16 3v4',
  // Comp (on the house), as drawn in Approvals.dc.html.
  gift: 'M3 8h18v4H3z M5 12v9h14v-9 M12 8v13 M12 8c-2-4-6-4-6-1s6 1 6 1zm0 0c2-4 6-4 6-1s-6 1-6 1z',
} as const;

/**
 * The PolySales mark, "the Price Tag" (polysales-logo-kit/HANDOFF.md): a P whose
 * bowl is a price tag, in the theme's logo ink, with the eyelet and string in its
 * ember. `size` is the height. Below 24 px the string is too thin to see, so it
 * is left out. Decorative by default (the name sits next to it); give `label`
 * when alone.
 */
export function Logo({ size = 30, label }: { size?: number; label?: string }) {
  const withString = size >= 24;
  const vbW = withString ? 82 : 70;
  return (
    <svg
      className="k-logo"
      height={size}
      width={Math.round((size * vbW) / 102)}
      viewBox={`23 9 ${vbW} 102`}
      fill="none"
      role={label ? 'img' : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      focusable="false"
    >
      <path d="M32 18V102" style={{ stroke: 'var(--k-logo-ink)' }} strokeWidth="16" strokeLinecap="round" />
      <path d="M32 18H62L84 44L62 70H32" style={{ stroke: 'var(--k-logo-ink)' }} strokeWidth="16" strokeLinejoin="round" />
      {withString && <path d="M66 41Q84 18 102 14" style={{ stroke: 'var(--k-logo-ember)' }} strokeWidth="3.5" strokeLinecap="round" />}
      <circle cx="63" cy="44" r="6" style={{ fill: 'var(--k-logo-ember)' }} />
    </svg>
  );
}

/** The tagline, as the lockups draw it (English in both languages until a native speaker translates it). */
export const TAGLINE = messages.en['brand.tagline'];

/** Lockup sizes, width / height (polysales-logo-kit/lockup-ratios.json). */
const RATIOS = {
  horizontal: 416.87 / 128,
  'horizontal-tagline': 416.87 / 128,
  stacked: 312.83 / 246.08,
  'stacked-tagline': 312.83 / 275.92,
} as const;

/**
 * The logo with the wordmark (outlined artwork, so no font needed), in the scheme
 * for the background: light lockups on light, dark on dark. `tagline` adds
 * "Tag every sale" under the wordmark.
 */
export function Lockup({ kind, scheme, height, tagline = false }: { kind: 'stacked' | 'horizontal'; scheme: 'dark' | 'light'; height: number; tagline?: boolean }) {
  const name = tagline ? (`${kind}-tagline` as const) : kind;
  // Intrinsic sizes from the SVG viewBoxes, so the space is kept before the image loads.
  return (
    <img
      className="k-lockup"
      src={`/brand/lockup-${name}-${scheme}.svg`}
      alt={tagline ? `PolySales · ${TAGLINE}` : 'PolySales'}
      height={height}
      width={Math.round(height * RATIOS[name])}
    />
  );
}

type TokenIcon = Exclude<keyof typeof tokens.icons, 'note'>;
export type IconName = TokenIcon | keyof typeof extra;

const paths: Record<string, string> = { ...tokens.icons, ...extra };

interface IconProps {
  name: IconName;
  size?: number;
  strokeWidth?: number;
  className?: string;
}

/** Decorative only: every icon sits next to a text label, so it is hidden from assistive tech. */
export function Icon({ name, size = 20, strokeWidth = 2.2, className }: IconProps) {
  return (
    <svg
      className={className}
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth={strokeWidth}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
      data-icon={name}
    >
      <path d={paths[name]} />
    </svg>
  );
}
