// fg-zettelkasten: added component (see VENDORED_PATCHES.md)
import { FullSlug, isAbsoluteURL, joinSegments, pathToRoot } from "../util/path"
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import style from "./styles/masthead.scss"

interface Logo {
  /** File under `quartz/static/`, or an absolute URL. */
  src: string
  alt: string
  href: string
  /** Height as a share of the masthead, 0 to 1. */
  scale?: number
}

interface Options {
  logos: Logo[]
  /** Short label at the right end, its parts separated by a dot. */
  label?: (slug: FullSlug) => string[]
}

/**
 * A full-width band above every page: partner logos and a short label.
 * Goes in the layout's `header` slot. Unused unless a layout lists it.
 */
export default ((opts: Options) => {
  const Masthead: QuartzComponent = ({ cfg, fileData }: QuartzComponentProps) => {
    const slug = fileData.slug!
    // 404 is served at any depth, so it needs the site's absolute path
    const base =
      slug === "404"
        ? new URL(`https://${cfg.baseUrl ?? "example.com"}`).pathname
        : pathToRoot(slug)
    const label = opts.label?.(slug) ?? []
    return (
      <div class="masthead">
        <div class="masthead-inner">
          <div class="masthead-logos">
            {opts.logos.map(({ src, alt, href, scale }) => (
              <a href={href}>
                <img
                  src={isAbsoluteURL(src) ? src : joinSegments(base, "static", src)}
                  alt={alt}
                  style={{ height: `calc(var(--masthead-height) * ${scale ?? 0.7})` }}
                />
              </a>
            ))}
          </div>
          {label.length > 0 && (
            <p class="masthead-label">
              {label.map((part) => (
                <span>{part}</span>
              ))}
            </p>
          )}
        </div>
      </div>
    )
  }

  Masthead.css = style
  return Masthead
}) satisfies QuartzComponentConstructor<Options>
