// Christmas + New Year theme. Active 12/1 - 1/7 (Taiwan time).
// Preview at any time with ?theme=holiday, turn off with ?theme=default.
(function () {
    const taipei = new Date(Date.now() + 8 * 60 * 60 * 1000);
    const month = taipei.getUTCMonth() + 1;
    const inSeason = month === 12 || (month === 1 && taipei.getUTCDate() <= 7);
    const newYear = month === 12 ? taipei.getUTCFullYear() + 1 : taipei.getUTCFullYear();

    const requested = new URLSearchParams(location.search).get('theme');
    if (requested) sessionStorage.setItem('theme', requested);
    const override = sessionStorage.getItem('theme');
    const active = override ? override === 'holiday' : inSeason;

    window.holidayTheme = {
        active,
        palette: ['#9F1D35', '#1F6B4A', '#D4A017', '#2F5D8A', '#C75B39', '#6B8F71']
    };
    if (!active) return;

    document.addEventListener('DOMContentLoaded', () => {
        document.body.classList.add('holiday');

        const sky = document.createElement('div');
        sky.className = 'holiday-sky';
        sky.setAttribute('aria-hidden', 'true');
        for (let i = 0; i < 36; i++) {
            const flake = document.createElement('i');
            flake.className = 'snow';
            const size = 2 + (i % 4);
            flake.style.cssText = `left:${(i * 37) % 100}%;width:${size}px;height:${size}px;` +
                `animation-duration:${9 + (i % 7)}s;animation-delay:-${(i * 1.7) % 14}s`;
            sky.appendChild(flake);
        }
        [[8, 18, 0], [90, 12, 1.4], [82, 70, 2.6]].forEach(([x, y, delay]) => {
            const burst = document.createElement('b');
            burst.className = 'firework';
            burst.style.cssText = `left:${x}%;top:${y}%;animation-delay:${delay}s`;
            sky.appendChild(burst);
        });
        document.body.prepend(sky);

        const banner = () => {
            const el = document.createElement('div');
            el.className = 'holiday-banner';
            el.textContent = `🎄 聖誕快樂 ✦ 迎接 ${newYear} 🎆`;
            return el;
        };
        document.querySelector('#dashboard-view main')?.prepend(banner());
        document.querySelector('#login-view > div')?.prepend(banner());
    });
})();
