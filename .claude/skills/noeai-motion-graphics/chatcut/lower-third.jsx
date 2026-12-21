import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// LOWER THIRD: a name with one line under it (a job title, what they do), in a bar near the bottom of the frame.
// Use it once, near the start, to say who is talking. It arrives, holds, fades out.
// Canvas 800 x 220. The bar hugs its words and sits 40 in from the left; the rest is empty room.
// Three looks (the "style" property): 1 = bar with an accent stripe, slides in from the left;
// 2 = the name on a bar and the line on an accent tag under it, pops in; 3 = centred, an accent line under the name, rises in.
// Every value below can also be passed as a property with the same name (see properties.json).

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",     // the bar
  textColor: "#FFFFFF",     // the name
  mutedColor: "#C4C4C4",    // the line under the name
  accentColor: "#FFFFFF",   // the stripe, the tag or the line
  onAccentColor: "#111111", // words on the accent tag (look 2)
  font: "Inter",
  style: "1",
};
// ===== THE WORDS: the person's own name and their own line, never invented =====
const TEXT = {
  name: "Your name",
  title: "What you do",  // empty = the name alone
};
// ===== TIMING, in seconds from the start of this graphic =====
const TIMING = { appearAt: 0 };

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

export default function LowerThird({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const appearAt = Number(or(props.appearAt, TIMING.appearAt));
  const name = props.name === undefined ? TEXT.name : props.name;
  const title = props.title === undefined ? TEXT.title : props.title;
  const font = or(props.font, LOOK.font);
  const style = String(or(props.style, LOOK.style));
  const cardColor = or(props.cardColor, LOOK.cardColor);
  const accentColor = or(props.accentColor, LOOK.accentColor);

  const pop = spring({ frame: frame - appearAt * fps, fps, config: { damping: 14, stiffness: 170, mass: 0.7 } });
  const later = spring({ frame: frame - (appearAt + 0.25) * fps, fps, config: { damping: 14, stiffness: 170, mass: 0.7 } });
  const fadeIn = interpolate(time, [appearAt, appearAt + 0.12], [0, 1], CLAMP);
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });

  const nameStyle = { fontFamily: font, fontWeight: 800, fontSize: 52, lineHeight: 1.1, letterSpacing: -1, color: or(props.textColor, LOOK.textColor), whiteSpace: "nowrap" };
  const titleStyle = { fontFamily: font, fontWeight: 500, fontSize: 34, lineHeight: 1.15, color: or(props.mutedColor, LOOK.mutedColor), whiteSpace: "nowrap" };
  const shadow = "0 14px 38px rgba(0,0,0,0.45)";
  let body = null;

  if (style === "2") {
    // The name bar pops in; the accent tag drops out from under it.
    const wrap = { position: "absolute", left: 40, top: 24, display: "flex", flexDirection: "column", alignItems: "flex-start", opacity: fadeIn * fadeOut };
    const bar = { backgroundColor: cardColor, borderRadius: "22px 22px 22px 0", padding: "20px 36px 22px", boxShadow: shadow, transform: "scale(" + interpolate(pop, [0, 1], [0.75, 1]) + ")", transformOrigin: "left bottom" };
    const tag = { backgroundColor: accentColor, borderRadius: "0 0 18px 18px", padding: "10px 26px 12px", opacity: interpolate(later, [0, 1], [0, 1], CLAMP), transform: "translateY(" + interpolate(later, [0, 1], [-34, 0]) + "px)" };
    const tagText = { ...titleStyle, fontWeight: 700, color: or(props.onAccentColor, LOOK.onAccentColor) };
    body = (
      <div style={wrap}>
        <div style={bar}><div style={nameStyle}>{name}</div></div>
        {title ? <div style={tag}><div style={tagText}>{title}</div></div> : null}
      </div>
    );
  } else if (style === "3") {
    // Centred. Rises into place, then the accent line draws from the middle.
    const wrap = { position: "absolute", left: 0, top: 20, width: 800, display: "flex", justifyContent: "center", opacity: fadeIn * fadeOut, transform: "translateY(" + interpolate(pop, [0, 1], [60, 0]) + "px)" };
    const bar = { backgroundColor: cardColor, borderRadius: 26, padding: "22px 44px 26px", boxShadow: shadow, display: "flex", flexDirection: "column", alignItems: "center" };
    const rule = { alignSelf: "stretch", height: 7, borderRadius: 4, backgroundColor: accentColor, margin: "12px 0", transform: "scaleX(" + interpolate(later, [0, 1], [0, 1], CLAMP) + ")" };
    body = (
      <div style={wrap}>
        <div style={bar}>
          <div style={nameStyle}>{name}</div>
          <div style={rule} />
          {title ? <div style={titleStyle}>{title}</div> : null}
        </div>
      </div>
    );
  } else {
    // A bar with an accent stripe down its left edge. Slides in from the left.
    const bar = {
      position: "absolute", left: 40, top: 30, display: "flex", alignItems: "stretch", overflow: "hidden",
      backgroundColor: cardColor, borderRadius: 26, boxShadow: shadow,
      opacity: fadeIn * fadeOut, transform: "translateX(" + interpolate(pop, [0, 1], [-220, 0]) + "px)",
    };
    const stripe = { width: 22, flex: "none", backgroundColor: accentColor };
    const col = { display: "flex", flexDirection: "column", justifyContent: "center", gap: 6, padding: "22px 40px 24px 30px" };
    body = (
      <div style={bar}>
        <div style={stripe} />
        <div style={col}>
          <div style={nameStyle}>{name}</div>
          {title ? <div style={titleStyle}>{title}</div> : null}
        </div>
      </div>
    );
  }

  return <AbsoluteFill>{body}</AbsoluteFill>;
}
