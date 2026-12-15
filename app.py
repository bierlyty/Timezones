from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = b"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Three Time Zones</title>
    <style>
        :root { color-scheme: dark; --gold: #dfbd86; --rule: #dfbd8638; }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100svh;
            display: grid;
            place-items: center;
            background: radial-gradient(ellipse at top, #242426, #111215 60%, #090a0c);
            color: #f8f3e9;
            text-align: center;
            font-family: Georgia, "Times New Roman", serif;
        }
        main { width: min(94vw, 1240px); padding: clamp(32px, 6vh, 84px) 0; }
        .crest, figcaption {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 18px;
            color: var(--gold);
        }
        .crest::before, .crest::after {
            content: "";
            width: 86px;
            height: 1px;
            background: linear-gradient(90deg, transparent, var(--gold));
        }
        .crest::after { transform: rotate(180deg); }
        h1 { margin: 14px 0 .75em; font: 400 clamp(36px, 5vw, 76px)/1.1 Georgia, serif; }
        em { color: var(--gold); }
        .collection { display: grid; grid-template-columns: repeat(3, 1fr); }
        figure { margin: 0; padding: 6px 0; }
        figure + figure { border-left: 1px solid var(--rule); }
        h2, .brand {
            margin: 0;
            font: 500 12px/1.5 Arial, sans-serif;
            text-transform: uppercase;
            letter-spacing: .24em;
            color: var(--gold);
        }
        figure svg {
            display: block;
            width: min(84%, 334px);
            height: auto;
            margin: 22px auto;
            filter: drop-shadow(0 14px 12px #000a);
        }
        .digital {
            font: 400 clamp(24px, 2.5vw, 34px)/1.25 Arial, sans-serif;
            font-variant-numeric: tabular-nums;
            letter-spacing: .025em;
        }
        .suffix { font-size: 14px; color: #d1c8bb; letter-spacing: .06em; }
        figcaption { flex-direction: column; gap: 6px; color: #eee6da; font-size: 23px; }
        figcaption::before {
            content: "";
            width: 44px;
            height: 1px;
            background: var(--rule);
            margin: 20px 0 13px;
        }
        .brand { font-size: 10px; letter-spacing: .19em; }
        @media (max-width: 760px) {
            .collection { grid-template-columns: 1fr; }
            figure + figure { margin-top: 32px; padding-top: 36px; border: 0; border-top: 1px solid var(--rule); }
            figure svg { margin: 14px auto; }
            .digital { font-size: 30px; }
        }
    </style>
</head>
<body>
    <main>
        <div class="crest" aria-hidden="true">
            <svg width="44" height="32" viewBox="0 0 44 32" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M9 23L3 7L15 16L22 3L29 16L41 7L35 23ZM10 27H34"/>
                <path d="M22 13L25 17L22 21L19 17Z" fill="currentColor"/>
            </svg>
        </div>
        <h1>Three <em>Time</em> Zones</h1>
        <div class="collection">
            <figure>
                <h2></h2>
                <svg viewBox="-150 -145 300 290" role="img" data-zone="America/Los_Angeles" id="oak"></svg>
                <div class="digital"><span></span> <span class="suffix"></span></div>
                <figcaption><span class="brand"></span><span class="model"></span></figcaption>
            </figure>
            <figure>
                <h2></h2>
                <svg viewBox="-150 -145 300 290" role="img" data-zone="America/Denver" id="sub"></svg>
                <div class="digital"><span></span> <span class="suffix"></span></div>
                <figcaption><span class="brand"></span><span class="model"></span></figcaption>
            </figure>
            <figure>
                <h2></h2>
                <svg viewBox="-150 -145 300 290" role="img" data-zone="America/New_York" id="terra"></svg>
                <div class="digital"><span></span> <span class="suffix"></span></div>
                <figcaption><span class="brand"></span><span class="model"></span></figcaption>
            </figure>
        </div>
    </main>
    <script>
        const models = {
            oak: ["Pacific", "Audemars Piguet", "Royal Oak", "#497aa8", "#071931"],
            sub: ["Mountain", "Rolex", "Submariner", "#30363a", "#040607"],
            terra: ["Eastern", "Omega", "Aqua Terra", "#6baba4", "#073937"]
        };

        function ring(count, mark) {
            return Array.from({length: count}, (_, i) =>
                `<g transform="rotate(${360 * i / count})">${mark(i)}</g>`
            ).join("");
        }

        function drawWatch(svg) {
            const id = svg.id;
            const [zone, brand, name, light, dark] = models[id];
            const oak = id === "oak";
            const sub = id === "sub";
            const metal = `url(#${id}-steel)`;
            const lume = "#f7f7e7";
            const radius = sub ? 92 : 105;
            const accent = id === "terra" ? "#ff9945" : "#e5edf3";
            const screw = `<circle cy="-118" r="5" fill="${metal}" stroke="#333"/>
                <path d="M-4 -118h8" stroke="#303438"/>`;
            const bezel = oak ? `
                <path d="M-51 -129H51L129 -51V51L51 129H-51L-129 51V-51Z"
                    fill="${metal}" stroke="#545b62" stroke-width="5" stroke-linejoin="round"/>
                ${ring(8, () => screw)}` : `
                <circle r="132" fill="${metal}" stroke="#525962"/>
                <circle r="124" fill="${sub ? '#101416' : metal}" stroke="#555"/>
                ${sub ? ring(60, i => {
                    if (!i) return '<path d="M-9 -121H9L0 -104Z" fill="white"/><circle cy="-115" r="4" fill="#d6dfca" stroke="#777"/>';
                    if (i % 10 === 0) return `<text y="-106" font-size="17" fill="white">${i}</text>`;
                    return i < 15 || i % 5 === 0
                        ? `<path d="M0 -120v${i % 5 ? 6 : 13}" stroke="white" stroke-width="2"/>` : "";
                }) : '<circle r="115" fill="none" stroke="#686e73" stroke-width="2"/>'}`;

            function marker(i) {
                if (sub) {
                    if (!i) return '<path d="M-9 -83H9L0 -63Z"/>';
                    if (i % 3) return '<circle cy="-75" r="6"/>';
                    return '<rect x="-4" y="-83" width="8" height="16"/>';
                }
                if (!oak) return '<path d="M-5 -96H5L0 -71Z"/>';
                return '<rect x="-3" y="-96" width="6" height="21" rx="1"/>';
            }

            svg.innerHTML = `
                <defs>
                    <linearGradient id="${id}-steel" x2="90%" y2="40%">
                        ${["#656d73","#fff","#939da4","#e8ebed","#7c838b","#fff","#555e65"]
                            .map((color,i) => `<stop offset="${i/6}" stop-color="${color}"/>`).join("")}
                    </linearGradient>
                    <radialGradient id="${id}-dial" cx="35%" cy="25%" r="80%">
                        <stop stop-color="${light}"/><stop offset="1" stop-color="${dark}"/>
                    </radialGradient>
                    <pattern id="${id}-grain" width="7" height="7" patternUnits="userSpaceOnUse">
                        <path d="${oak ? 'M0 7V0H7' : 'M0 0H7'}" fill="none" stroke="black" stroke-width="2"/>
                        <path d="M0 1H7" stroke="white" stroke-width=".5"/>
                    </pattern>
                </defs>
                <g text-anchor="middle" font-family="Arial, sans-serif">
                    <rect x="125" y="-11" width="17" height="22" rx="4" fill="${metal}" stroke="#555"/>
                    ${bezel}
                    <circle r="${radius+3}" fill="url(#${id}-dial)" stroke="#202226" stroke-width="4"/>
                    ${sub ? "" : `<circle r="105" fill="url(#${id}-grain)" opacity=".28"/>`}
                    ${ring(60, i => `<path d="M0 -${radius}v5" stroke="white" stroke-width="${i%5 ? 1 : 2}"/>`)}
                    <g fill="${lume}" stroke="${metal}" stroke-width="2">${ring(12, marker)}</g>
                    <g fill="white" font-family="Georgia, serif">
                        <text y="-44" font-size="16">${oak ? "AP" : sub ? "&#9819;" : "&#937;"}</text>
                        <text y="-31" font-size="${oak ? 9 : 12}">${brand.toUpperCase()}</text>
                        <text y="40" font-size="9" letter-spacing="1">${name.toUpperCase()}</text>
                        <text y="51" font-size="6" letter-spacing="1">AUTOMATIC</text>
                    </g>
                    <g stroke="#25282c" stroke-width=".8" fill="${lume}">
                        <g class="hour">
                            <path d="M-5 9V-51L0 -61L5 -51V9Z" stroke="${metal}" stroke-width="3"/>
                            ${sub ? '<circle cy="-40" r="10"/><path d="M0 -50v10l9 5m-9 -5l-9 5" stroke-width="2"/>' : ""}
                        </g>
                        <g class="minute">
                            <path d="M-3 10V-80L0 -89L3 -80V10Z" stroke="${metal}" stroke-width="2"/>
                            ${id === "terra" ? '<path d="M0 -98L-7 -80H7Z"/>' : ""}
                        </g>
                        <g class="second" fill="${accent}">
                            <rect x="-1" y="-${radius-3}" width="2" height="${radius+20}"/>
                            <circle cy="19" r="3"/>
                        </g>
                        <circle r="5" fill="${metal}"/>
                    </g>
                </g>`;

            const formatter = new Intl.DateTimeFormat("en-US", {
                timeZone: svg.dataset.zone, hour: "numeric", minute: "2-digit",
                second: "2-digit", timeZoneName: "short"
            });
            const hands = ["hour", "minute", "second"].map(key => svg.querySelector("." + key));
            const figure = svg.closest("figure");
            figure.querySelector("h2").textContent = zone + " Time";
            figure.querySelector(".brand").textContent = brand;
            figure.querySelector(".model").textContent = name;
            const digital = figure.querySelector(".digital span");
            const suffix = figure.querySelector(".suffix");
            let lastSecond;
            return (now, angle) => {
                hands[2].setAttribute("transform", `rotate(${angle})`);

                const second = Math.floor(now.getTime() / 1000);
                if (second === lastSecond) return;
                lastSecond = second;
                const parts = formatter.formatToParts(now);
                const value = key => Number(parts.find(part => part.type === key).value);
                const seconds = value("second");
                const minutes = value("minute") + seconds / 60;
                const hours = value("hour") % 12 + minutes / 60;
                [hours * 30, minutes * 6].forEach((angle, i) =>
                    hands[i].setAttribute("transform", `rotate(${angle})`));
                digital.textContent = parts.slice(0, 5).map(part => part.value).join("");
                suffix.textContent = parts.slice(5).map(part => part.value).join("").trim();
                svg.setAttribute("aria-label", `${brand} ${name}, ${zone} Time, ${digital.textContent} ${suffix.textContent}`);
            };
        }

        const clocks = Array.from(document.querySelectorAll("svg[data-zone]"), drawWatch);
        function updateClocks() {
            const now = new Date();
            // All three time zones share the same position within the minute.
            const angle = (now.getTime() % 60000) * 360 / 60000;
            clocks.forEach(update => update(now, angle));
            requestAnimationFrame(updateClocks);
        }
        updateClocks();
    </script>
</body>
</html>
"""


class LinksHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.partition("?")[0] != "/":
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), LinksHandler) as server:
        server.serve_forever()
