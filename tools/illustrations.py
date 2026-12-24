HALO = '<circle class="halo" cx="80" cy="80" r="76"></circle>'
def g(s): return HALO + '<g class="ca">' + s + '</g>'
SH = lambda cx, cy, rx, ry=5: f'<ellipse class="sh" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"></ellipse>'
CA = {}

# 1 Murphy — buttered toast falling butter-side down
CA[1] = g(
    SH(80, 136, 34) +
    '<path d="M56 20l4 9M80 14v11M104 20l-4 9"></path>'
    '<g transform="rotate(150 80 74)">'
    '<path class="br" d="M48 102V64C34 60 36 34 56 36C62 24 98 24 104 36C124 34 126 60 112 64V102Z"></path>'
    '<path class="cr" d="M56 94V66C46 62 48 44 60 44C66 36 94 36 100 44C112 44 114 62 104 66V94Z"></path>'
    '<rect class="gd" x="60" y="46" width="40" height="16" rx="5"></rect>'
    '<path class="hl" d="M64 50h16v3H64z"></path>'
    '</g>'
)

# 2 Parkinson — the job balloons to fill every day you give it
CA[2] = g(
    SH(80, 138, 46) +
    '<rect class="w" x="30" y="34" width="100" height="98" rx="10"></rect>'
    '<path class="co" d="M30 44a10 10 0 0 1 10-10h80a10 10 0 0 1 10 10v12H30z"></path>'
    '<rect class="gr" x="50" y="24" width="10" height="20" rx="5"></rect><rect class="gr" x="100" y="24" width="10" height="20" rx="5"></rect>'
    '<path class="gd" d="M38 68c10-6 74-6 84 0 6 18 6 42 0 56-10 6-74 6-84 0-6-14-6-38 0-56z"></path>'
    '<path class="hl" d="M48 74c8-3 20-3 28-2-2 4-24 6-28 2z"></path>'
    '<path d="M80 90v-10M76 84l4-4 4 4M80 104v10M76 110l4 4 4-4M64 97H52M58 93l-6 4 6 4M96 97h12M102 93l6 4-6 4"></path>'
)

# 3 Hofstadter — an alarm clock with a smaller alarm clock inside
CA[3] = g(
    SH(80, 138, 36) +
    '<path class="gd" d="M38 46a16 16 0 0 1 26-14zM122 46a16 16 0 0 0-26-14z"></path>'
    '<path d="M54 122l-8 12M106 122l8 12"></path>'
    '<circle class="co" cx="80" cy="84" r="46"></circle><circle class="w" cx="80" cy="84" r="36"></circle>'
    '<path d="M80 54v6M80 108v6M50 84h6M104 84h6"></path>'
    '<path d="M80 84V62M80 84l-16 8" style="stroke-width:3.5"></path>'
    '<circle class="co" cx="98" cy="100" r="13"></circle><circle class="w" cx="98" cy="100" r="9"></circle>'
    '<path d="M98 100v-6M98 100l4 2" style="stroke-width:2"></path>'
    '<path class="hl" d="M50 66c4-10 12-16 20-18-6 6-12 12-14 20z"></path>'
)

# 4 Hanlon — a spill with an angel's halo: clumsy, not cruel
CA[4] = g(
    SH(80, 128, 50) +
    '<ellipse cx="62" cy="30" rx="18" ry="6" style="fill:none;stroke:#F4C542;stroke-width:5"></ellipse>'
    '<path class="br" d="M70 112c16-8 44-8 58 0 8 6-2 14-26 14s-42-2-40-8c1-3 3-4 8-6z"></path>'
    '<g transform="rotate(-64 62 86)">'
    '<path class="w" fill-rule="evenodd" d="M46 68h-6a16 16 0 0 0 0 32h8v-8h-8a8 8 0 0 1 0-16h6z"></path>'
    '<path class="w" d="M42 58h40l-5 52H47Z"></path><path class="co" d="M43 70h38l-1 12H44z"></path>'
    '</g>'
    '<path d="M104 70c3 6 3 10 0 12-3-2-3-6 0-12z" class="sk"></path>'
)

# 5 Pareto — the 80/20 pie
CA[5] = g(
    SH(80, 136, 44) +
    '<path class="gd" d="M76 84V36a48 48 0 1 0 45.6 33.2z"></path>'
    '<path class="sk" d="M86 74V26a48 48 0 0 1 45.6 33.2z"></path>'
    '<path class="hl" d="M42 64c6-14 18-22 30-24-10 8-18 14-22 26z"></path>'
    '<text x="62" y="104" style="fill:#1E2A36;stroke:none;font:700 20px \'Space Grotesk\',sans-serif">80</text>'
    '<text x="99" y="56" style="fill:#1E2A36;stroke:none;font:700 13px \'Space Grotesk\',sans-serif">20</text>'
)

# 6 Hick — too many doors, one person deciding
CA[6] = g(
    SH(80, 136, 56) +
    '<path class="co" d="M20 128V62a8 8 0 0 1 8-8h14a8 8 0 0 1 8 8v66z"></path>'
    '<path class="sk" d="M55 128V48a8 8 0 0 1 8-8h14a8 8 0 0 1 8 8v80z"></path>'
    '<path class="gd" d="M90 128V56a8 8 0 0 1 8-8h14a8 8 0 0 1 8 8v72z"></path>'
    '<path class="w" d="M124 128V66a8 8 0 0 1 8-8h6a8 8 0 0 1 8 8v62z"></path>'
    '<circle class="dk" cx="45" cy="94" r="2"></circle><circle class="dk" cx="80" cy="90" r="2"></circle><circle class="dk" cx="115" cy="92" r="2"></circle>'
    '<path d="M14 130h134"></path>'
    '<circle class="w" cx="80" cy="18" r="11"></circle><path d="M76 15c0-5 8-5 8 0 0 3-4 3-4 6M80 25v.5" style="stroke-width:2.5"></path>'
)

# 7 Peter — top of the ladder, out of his depth
CA[7] = g(
    SH(80, 140, 36) +
    '<path class="br" d="M50 142L58 54h8l-8 88zM110 142L102 54h-8l8 88z"></path>'
    '<path d="M56 122h48M58 100h44M60 78h40" style="stroke-width:12"></path>'
    '<path d="M56 122h48M58 100h44M60 78h40" style="stroke:#B9773F;stroke-width:7"></path>'
    '<path d="M62 58h10M88 58h10" style="stroke-width:12"></path><path d="M62 58h10M88 58h10" style="stroke:#B9773F;stroke-width:7"></path>'
    '<path class="sk" d="M68 48l4-18h16l4 18z"></path><path class="co" d="M80 30l-3 6 3 10 3-10z"></path>'
    '<circle class="cr" cx="80" cy="20" r="10"></circle>'
    '<path d="M74 48l-4 8M86 48l4 8"></path>'
    '<path d="M112 22c0-8 12-8 12 0 0 5-6 5-6 10M118 38v.5"></path>'
    '<path class="sk" d="M98 14c3 5 3 8 0 10-3-2-3-5 0-10z"></path>'
)

# 8 Dunning–Kruger — Mount Stupid, the valley, then the real summit
CA[8] = g(
    '<path class="gr" d="M60 132L104 50l40 82z"></path><path class="w" d="M104 50l-12 22 8-4 6 6 8-4z"></path>'
    '<path class="sk" d="M14 132L46 70l12 18 10-12 26 56z"></path>'
    '<path class="w" d="M46 70l-8 16 6-3 4 4 6-6z"></path>'
    '<path d="M46 70V44"></path><path class="gd" d="M46 44h22l-6 7 6 7H46z"></path>'
    '<path d="M10 132h140"></path>'
    '<circle class="co" cx="84" cy="122" r="4"></circle>'
)

# 9 Goodhart — painting the bullseye around where the arrow landed
CA[9] = g(
    SH(76, 140, 36) +
    '<circle class="co" cx="74" cy="84" r="44"></circle><circle class="w" cx="74" cy="84" r="32"></circle>'
    '<circle class="co" cx="74" cy="84" r="20"></circle><circle class="w" cx="74" cy="84" r="9"></circle>'
    '<g transform="translate(74 84) rotate(-45)">'
    '<path d="M0 0H68" style="stroke-width:9"></path><path d="M0 0H68" style="stroke:#B9773F;stroke-width:4"></path>'
    '<path class="co" d="M52 -2H66L74 -14H60Z"></path><path class="co" d="M52 2H66L74 14H60Z"></path>'
    '</g>'
    '<path class="gr" d="M20 116h24l-3 22H23z"></path><path class="gd" d="M20 116c4-5 20-5 24 0z"></path>'
    '<path d="M32 110l12-26" style="stroke-width:9"></path><path d="M32 110l12-26" style="stroke:#B9773F;stroke-width:4"></path>'
    '<path class="gd" d="M42 76l9 4-5 10-9-4z"></path>'
)

# 10 Occam — the razor turns a tangle into one clean thread
CA[10] = g(
    SH(80, 136, 56) +
    '<path d="M34 106C24 50 58 26 70 52S46 92 80 80S104 24 122 46S142 92 126 106" style="stroke-width:10"></path>'
    '<path d="M34 106C24 50 58 26 70 52S46 92 80 80S104 24 122 46S142 92 126 106" style="stroke:#8EC5E8;stroke-width:5" stroke-dasharray="7 6"></path>'
    '<path d="M34 106H126" style="stroke-width:12"></path><path d="M34 106H126" style="stroke:#F4C542;stroke-width:7"></path>'
    '<path class="co" d="M34 106C30 100 20 94 20 82a14 14 0 0 1 28 0c0 12-10 18-14 24z"></path><circle class="w" cx="34" cy="82" r="7"></circle><text x="34" y="86" text-anchor="middle" style="fill:#1E2A36;stroke:none;font:700 10px \'Space Grotesk\',sans-serif">A</text>'
    '<path class="co" d="M126 106C122 100 112 94 112 82a14 14 0 0 1 28 0c0 12-10 18-14 24z"></path><circle class="w" cx="126" cy="82" r="7"></circle><text x="126" y="86" text-anchor="middle" style="fill:#1E2A36;stroke:none;font:700 10px \'Space Grotesk\',sans-serif">B</text>'
)

# 11 Chesterton — a fence in the middle of nowhere, and a question
CA[11] = g(
    '<path class="sk" d="M10 128c30-10 110-10 140 0v8H10z" style="fill:#9BCB7A"></path>'
    + ''.join(f'<path class="br" d="M{x} 122V70l8-10 8 10v52z"></path>' for x in (26, 48, 96, 118)) +
    '<path class="br" d="M20 84h120v8H20zM20 104h120v8H20z"></path>'
    '<path d="M80 66V40" style="stroke-width:10"></path><path d="M80 66V40" style="stroke:#B9773F;stroke-width:5"></path>'
    '<rect class="gd" x="58" y="12" width="44" height="32" rx="5"></rect>'
    '<path d="M74 22c0-6 12-6 12 0 0 5-6 4-6 9M80 37v.5" style="stroke-width:3"></path>'
)

# 12 Brooks — too many cooks in one late pot
CA[12] = g(
    SH(80, 140, 46) +
    '<path d="M56 54l-10-30M70 52l-4-34M90 52l4-34M104 54l10-30M80 52V14" style="stroke-width:11"></path>'
    '<path d="M56 54l-10-30M70 52l-4-34M90 52l4-34M104 54l10-30M80 52V14" style="stroke:#B9773F;stroke-width:6"></path>'
    '<ellipse class="br" cx="46" cy="22" rx="5" ry="8" transform="rotate(-18 46 22)"></ellipse><ellipse class="br" cx="66" cy="16" rx="5" ry="8"></ellipse><ellipse class="br" cx="80" cy="12" rx="5" ry="8"></ellipse><ellipse class="br" cx="94" cy="16" rx="5" ry="8"></ellipse><ellipse class="br" cx="114" cy="22" rx="5" ry="8" transform="rotate(18 114 22)"></ellipse>'
    '<path class="gr" d="M34 58h92l-8 64a12 12 0 0 1-12 10H54a12 12 0 0 1-12-10z"></path>'
    '<rect class="gr" x="28" y="52" width="104" height="12" rx="6"></rect>'
    '<path class="hl" d="M46 70h6l-4 40h-5z"></path>'
    '<circle class="co" cx="128" cy="112" r="16"></circle><circle class="w" cx="128" cy="112" r="11"></circle>'
    '<path d="M128 112v-7M128 112l5 3" style="stroke-width:2"></path>'
)

# 13 Kidlin — write the problem down, half solved
CA[13] = g(
    SH(76, 140, 40) +
    '<rect class="br" x="34" y="24" width="80" height="112" rx="8"></rect>'
    '<rect class="w" x="42" y="36" width="64" height="92" rx="3"></rect>'
    '<rect class="gr" x="58" y="18" width="32" height="14" rx="4"></rect>'
    '<path d="M50 52c5-6 9 6 14 0s9 6 14 0 9 6 14 0" style="stroke-width:2"></path>'
    '<path d="M50 74h40M50 88h30" style="stroke-width:2.5"></path>'
    '<path d="M52 106l8 8 16-18" style="stroke:#2E9E6B;stroke-width:5"></path>'
    '<g transform="rotate(28 122 92)"><rect class="gd" x="116" y="50" width="12" height="62" rx="2"></rect>'
    '<rect class="co" x="116" y="44" width="12" height="10" rx="3"></rect><path class="cr" d="M116 112h12l-6 14z"></path></g>'
)

# 14 Falkland — two roads, an hourglass: wait until you must choose
CA[14] = g(
    '<path d="M10 134h140" style="stroke-width:2.5"></path>'
    '<rect class="br" x="76" y="34" width="8" height="100" rx="3"></rect>'
    '<path class="gd" d="M84 40h42l12 11-12 11H84z"></path>'
    '<path class="w" d="M76 70H34L22 81l12 11h42z"></path>'
    '<path class="gr" d="M108 104h26M108 134h26" style="stroke-width:3"></path>'
    '<path class="sk" d="M111 104h20c0 10-8 12-8 15s8 5 8 15h-20c0-10 8-12 8-15s-8-5-8-15z"></path>'
    '<path class="gd" d="M115 130h12l-6-6z"></path>'
)

# 15 Segal — two watches, two different times
CA[15] = g(
    SH(80, 140, 54) +
    '<rect class="co" x="34" y="28" width="24" height="104" rx="8"></rect>'
    '<rect class="sk" x="102" y="28" width="24" height="104" rx="8"></rect>'
    '<circle class="gd" cx="46" cy="80" r="24"></circle><circle class="w" cx="46" cy="80" r="18"></circle>'
    '<circle class="gd" cx="114" cy="80" r="24"></circle><circle class="w" cx="114" cy="80" r="18"></circle>'
    '<path d="M46 80V68M46 80h9M114 80l-7-9M114 80l10 4" style="stroke-width:3"></path>'
    '<circle class="w" cx="80" cy="34" r="12"></circle><path d="M76 31c0-5 8-5 8 0 0 3-4 3-4 6M80 42v.5" style="stroke-width:2.5"></path>'
)

CSS = (".ca{stroke:#1E2A36;stroke-width:2.5;stroke-linejoin:round;stroke-linecap:round}\n"
       ".w{fill:#fff}.cr{fill:#FBEBD0}.gd{fill:#F4C542}.co{fill:#E9785A}.sk{fill:#8EC5E8}.gr{fill:#C9CED6}.br{fill:#B9773F}.dk{fill:#1E2A36}\n"
       ".sh{fill:#000;fill-opacity:.2;stroke:none}.hl{fill:#fff;fill-opacity:.6;stroke:none}\n")
