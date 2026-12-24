
(() => {
    // Christmas season / Новогодний период
    const today = new Date();
    const month = today.getMonth() + 1;
    const day = today.getDate();

    const isChristmasSeason =
        (month === 12 && day >= 14) ||
        (month === 1 && day <= 14);

    if (!isChristmasSeason) return;

    // Keep decorations consistent between pages
    // Сохраняем одинаковое оформление между страницами
let seed = sessionStorage.getItem('christmasSeed');

if (!seed) {
    seed = String(Date.now());
    sessionStorage.setItem('christmasSeed', seed);
}

let randomState = Number(seed) >>> 0;

function random() {
    randomState = (
        Math.imul(1664525, randomState) + 1013904223
    ) >>> 0;

    return randomState / 4294967296;
}

    const reducedMotion = window.matchMedia(
        '(prefers-reduced-motion: reduce)'
    ).matches;

    // Create snowflakes / Создаём снежинки
    function createSnow() {
        if (reducedMotion) return;

        const isMobile = window.innerWidth <= 800;
        const snowflakeCount = isMobile ? 48 : 140;
        const fragment = document.createDocumentFragment();

        for (let i = 0; i < snowflakeCount; i++) {
            const snowflake = document.createElement('div');
            snowflake.className = 'snowflake';
            snowflake.setAttribute('aria-hidden', 'true');

            const near = random() > 0.8;

            const size = near
                ? random() * 4 + 3
                : random() * 2 + 1;

            const duration = near
                ? random() * 6 + 6
                : random() * 12 + 12;

            snowflake.style.left = random() * 100 + 'vw';
            snowflake.style.width = size + 'px';
            snowflake.style.height = size + 'px';
            snowflake.style.opacity = random() * 0.65 + 0.2;
            snowflake.style.filter = near ? 'blur(1.3px)' : 'blur(0.3px)';
            snowflake.style.animationDuration = duration + 's';
            snowflake.style.animationDelay =
                -(random() * duration) + 's';

            fragment.appendChild(snowflake);
        }

        document.body.appendChild(fragment);
    }

    // Garland colors / Цвета гирлянды
    const garland = document.querySelector('.christmas-garland');

    const lightColors = [
        '#D94A40',
        '#DDB45C',
        '#4C9B65',
        '#528CC9'
    ];

    // Create the Christmas garland
    // Создаём новогоднюю гирлянду
    function createGarland() {
        if (!garland) return;

        garland.replaceChildren();

        const width = window.innerWidth;
        const fragment = document.createDocumentFragment();

        // Garland wires / Провода гирлянды
        for (let x = 0; x < width; x += 120) {
            const wire = document.createElement('div');

            wire.className = 'garland-wire';
            wire.style.left = x + 'px';

            fragment.appendChild(wire);
        }

        // Garland lights / Лампочки гирлянды
        for (let x = 8; x < width; x += 16 + random() * 10) {
            const light = document.createElement('div');

            light.className = 'garland-light';

            const position = (x % 120) / 120;

            const sag = 6 * Math.sqrt(
                1 - Math.pow(2 * position - 1, 2)
            );

            light.style.left = x + 'px';
            light.style.top = (sag + random() * 3) + 'px';

            light.style.width = (5 + random() * 3) + 'px';
            light.style.height = (9 + random() * 4) + 'px';

            light.style.transform =
                `rotate(${random() * 50 - 25}deg)`;

            light.style.setProperty(
                '--light-color',
                lightColors[Math.floor(random() * lightColors.length)]
            );

            light.style.animationDelay =
                -(random() * 5) + 's';

            light.style.animationDuration =
                (3 + random() * 3) + 's';

            fragment.appendChild(light);
        }

        garland.appendChild(fragment);
    }

    createSnow();
    createGarland();

    // Rebuild the garland after resizing
    // Перестраиваем гирлянду после изменения размера окна
    let resizeTimer;

    window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(createGarland, 150);
    });
})();