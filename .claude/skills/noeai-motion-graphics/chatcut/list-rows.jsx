import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// LIST ROWS: up to three numbered rows, stacked. Each row pops in on its own moment and stays.
// Canvas 600 x 400. Each row is 540 wide. A row with empty text is not drawn.
// Three looks (the "style" property): 1 = round badge on the left, rows pop in from the left; 2 = square badge on the
// right, rows slide in from the right; 3 = no badge, a big number in the accent colour, rows drop in from above.
// Keep each row to a few words: this text must be readable on a phone.

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",     // each row
  textColor: "#FFFFFF",     // the words
  accentColor: "#FFFFFF",   // the number badge
  onAccentColor: "#111111", // the number on the badge
  font: "Inter",
  style: "1",
};
// ===== THE WORDS: the person's own list items =====
const TEXT = { text1: "First item", text2: "Second item", text3: "Third item", startNumber: 1 };
// ===== TIMING: the second each row appears, from the start of this graphic =====
const TIMING = { beat1: 0, beat2: 0.6, beat3: 1.2 };

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

export default function ListRows({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const font = or(props.font, LOOK.font);
  const style = String(or(props.style, LOOK.style));
  const startNumber = Number(or(props.startNumber, TEXT.startNumber));
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });

  const keep = (value, fallback) => (value === undefined ? fallback : value);
  const rows = [
    { key: "row1", text: keep(props.text1, TEXT.text1), beat: Number(or(props.beat1, TIMING.beat1)), number: startNumber },
    { key: "row2", text: keep(props.text2, TEXT.text2), beat: Number(or(props.beat2, TIMING.beat2)), number: startNumber + 1 },
    { key: "row3", text: keep(props.text3, TEXT.text3), beat: Number(or(props.beat3, TIMING.beat3)), number: startNumber + 2 },
  ].filter((r) => r.text);

  const wrap = { position: "absolute", left: 30, top: 26, width: 540, display: "flex", flexDirection: "column", gap: 16, opacity: fadeOut };
  const nodes = rows.map((r) => {
    const pop = spring({ frame: frame - r.beat * fps, fps, config: { damping: 13, stiffness: 190, mass: 0.6 } });
    const opacity = interpolate(time, [r.beat, r.beat + 0.1], [0, 1], CLAMP);
    const row = {
      minHeight: 104, boxSizing: "border-box", borderRadius: 28, backgroundColor: or(props.cardColor, LOOK.cardColor),
      boxShadow: "0 12px 32px rgba(0,0,0,0.4)", display: "flex", flexDirection: style === "2" ? "row-reverse" : "row", justifyContent: style === "2" ? "space-between" : "flex-start",
      alignItems: "center", gap: 22, padding: style === "2" ? "14px 18px 14px 28px" : "14px 26px 14px 18px",
      opacity: opacity,
      transform: style === "2" ? "translateX(" + interpolate(pop, [0, 1], [140, 0]) + "px)"
        : style === "3" ? "translateY(" + interpolate(pop, [0, 1], [-46, 0]) + "px)"
        : "translateX(" + interpolate(pop, [0, 1], [-40, 0]) + "px) scale(" + interpolate(pop, [0, 1], [0.9, 1]) + ")",
    };
    const accent = or(props.accentColor, LOOK.accentColor);
    const badge = {
      width: 68, height: 68, borderRadius: style === "2" ? 16 : 34, flex: "none", backgroundColor: style === "3" ? "transparent" : accent,
      display: "flex", alignItems: "center", justifyContent: "center",
      fontFamily: font, fontWeight: 900, fontSize: style === "3" ? 62 : 38, lineHeight: 1, color: style === "3" ? accent : or(props.onAccentColor, LOOK.onAccentColor),
    };
    const text = { fontFamily: font, fontWeight: 700, fontSize: 38, lineHeight: 1.15, letterSpacing: -0.5, color: or(props.textColor, LOOK.textColor), minWidth: 0, overflowWrap: "break-word" };
    return (
      <div key={r.key} style={row}>
        <div style={badge}>{r.number}</div>
        <div style={text}>{r.text}</div>
      </div>
    );
  });

  return (
    <AbsoluteFill>
      <div style={wrap}>{nodes}</div>
    </AbsoluteFill>
  );
}
