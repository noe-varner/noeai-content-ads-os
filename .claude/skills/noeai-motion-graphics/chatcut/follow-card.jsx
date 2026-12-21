import React from "react";
import { AbsoluteFill, Img, useCurrentFrame, useVideoConfig, interpolate, spring, Easing } from "remotion";

// FOLLOW CARD: the person's handle with a Follow button that gets "tapped" on the word "follow".
// Canvas 800 x 240. The card is 720 x 170 in the middle.
// The handle comes from "Handles" in reference/config.md. Never show a follower count or any number here.

// ===== THE LOOK: from "Graphic colours" / "Brand colours" in reference/config.md =====
const LOOK = {
  cardColor: "#1A1A1A",
  textColor: "#FFFFFF",     // the handle
  mutedColor: "#C4C4C4",    // the line under the handle
  accentColor: "#FFFFFF",   // the button and the ring round the photo
  onAccentColor: "#111111", // the words on the button
  font: "Inter",
};
// ===== THE WORDS: the person's own =====
const TEXT = {
  handle: "@yourhandle",
  subline: "",              // one short line under the handle, about 18 letters at most (longer gets cut off); empty = none
  buttonText: "Follow",
  followedText: "Following",
  photoId: "",              // the ChatCut asset id of their profile photo; empty = their first letter instead
};
// ===== TIMING, in seconds from the start of this graphic =====
const TIMING = { appearAt: 0, tapAt: 0.8 };  // tapAt = the moment they say "follow"

const or = (value, fallback) => (value === undefined || value === null || value === "" ? fallback : value);
const CLAMP = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

export default function FollowCard({ item }) {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const props = item.props || {};
  const time = frame / fps;
  const total = durationInFrames / fps;
  const appearAt = Number(or(props.appearAt, TIMING.appearAt));
  const tapAt = Number(or(props.tapAt, TIMING.tapAt));
  const handle = props.handle === undefined ? TEXT.handle : props.handle;
  const subline = props.subline === undefined ? TEXT.subline : props.subline;
  const photoId = props.photoId === undefined ? TEXT.photoId : props.photoId;
  const font = or(props.font, LOOK.font);
  const accent = or(props.accentColor, LOOK.accentColor);
  const onAccent = or(props.onAccentColor, LOOK.onAccentColor);
  const cardColor = or(props.cardColor, LOOK.cardColor);
  const textColor = or(props.textColor, LOOK.textColor);

  const pop = spring({ frame: frame - appearAt * fps, fps, config: { damping: 12, stiffness: 170, mass: 0.7 } });
  const fadeIn = interpolate(time, [appearAt, appearAt + 0.1], [0, 1], CLAMP);
  const fadeOut = interpolate(time, [Math.max(0, total - 0.2), total], [1, 0], { ...CLAMP, easing: Easing.in(Easing.cubic) });
  const press = interpolate(time, [tapAt - 0.08, tapAt, tapAt + 0.14], [1, 0.86, 1], { ...CLAMP, easing: Easing.out(Easing.cubic) });
  const followed = time >= tapAt;
  const ring = interpolate(time, [tapAt, tapAt + 0.45], [0, 1], CLAMP);
  const checkDraw = interpolate(time, [tapAt + 0.02, tapAt + 0.22], [24, 0], CLAMP);

  const card = {
    position: "absolute", left: 40, top: 35, width: 720, height: 170, boxSizing: "border-box", borderRadius: 85,
    backgroundColor: cardColor, boxShadow: "0 16px 44px rgba(0,0,0,0.45)", border: "3px solid rgba(255,255,255,0.10)",
    display: "flex", alignItems: "center", padding: "0 22px 0 18px",
    opacity: fadeIn * fadeOut, transform: "scale(" + interpolate(pop, [0, 1], [0.6, 1]) + ") rotate(" + interpolate(pop, [0, 1], [-8, 0]) + "deg)",
  };
  const photoWrap = {
    width: 120, height: 120, borderRadius: 60, overflow: "hidden", flex: "none", boxSizing: "border-box", border: "5px solid " + accent,
    backgroundColor: accent, display: "flex", alignItems: "center", justifyContent: "center",
    fontFamily: font, fontWeight: 900, fontSize: 58, lineHeight: 1, color: onAccent,
  };
  const photo = { width: "100%", height: "100%", objectFit: "cover" };
  const initial = handle.replace("@", "").slice(0, 1).toUpperCase();
  const photoNode = photoId ? <Img src={photoId} style={photo} /> : <span>{initial}</span>;
  const textCol = { flex: 1, marginLeft: 22, minWidth: 0, display: "flex", flexDirection: "column", justifyContent: "center", gap: 6 };
  const handleStyle = { fontFamily: font, fontWeight: 800, fontSize: 36, lineHeight: 1.1, letterSpacing: -0.5, color: textColor, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" };
  const subStyle = { fontFamily: font, fontWeight: 500, fontSize: 26, lineHeight: 1.15, color: or(props.mutedColor, LOOK.mutedColor), whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" };
  const subNode = subline ? <div style={subStyle}>{subline}</div> : null;
  const btnWrap = { position: "relative", flex: "none", marginLeft: 14, transform: "scale(" + press + ")" };
  const btn = {
    minWidth: 190, height: 84, boxSizing: "border-box", borderRadius: 42, padding: "0 22px", display: "flex", alignItems: "center", justifyContent: "center", gap: 8,
    backgroundColor: followed ? cardColor : accent, border: "5px solid " + accent,
    fontFamily: font, fontWeight: 800, fontSize: 30, lineHeight: 1, color: followed ? textColor : onAccent, whiteSpace: "nowrap",
  };
  const ringStyle = { position: "absolute", inset: 0, borderRadius: 42, border: "6px solid " + accent, transform: "scale(" + (1 + ring * 0.5) + ")", opacity: followed ? (1 - ring) * 0.8 : 0 };
  const check = followed ? (
    <svg width="28" height="28" viewBox="0 0 24 24">
      <path d="M4 12.5 L9.5 18 L20 6.5" fill="none" stroke={textColor} strokeWidth="3.4" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="24" strokeDashoffset={checkDraw} />
    </svg>
  ) : null;
  const label = followed ? (props.followedText === undefined ? TEXT.followedText : props.followedText) : (props.buttonText === undefined ? TEXT.buttonText : props.buttonText);

  return (
    <AbsoluteFill>
      <div style={card}>
        <div style={photoWrap}>{photoNode}</div>
        <div style={textCol}>
          <div style={handleStyle}>{handle}</div>
          {subNode}
        </div>
        <div style={btnWrap}>
          <div style={ringStyle} />
          <div style={btn}>{check}<span>{label}</span></div>
        </div>
      </div>
    </AbsoluteFill>
  );
}
