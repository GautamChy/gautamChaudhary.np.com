
document.documentElement.classList.add('js');

// Mobile menu
const toggle = document.querySelector('.nav-toggle');
const links = document.querySelector('.nav-links');
if (toggle && links) {
    toggle.addEventListener('click', () => {
        const open = links.classList.toggle('open');
        toggle.setAttribute('aria-expanded', open);
    });
}

// Fade sections in as you scroll
const items = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });
    items.forEach((el) => observer.observe(el));
} else {
    items.forEach((el) => el.classList.add('visible'));
}



// ================= Typing effect =================
const typed = document.getElementById('typed');
if (typed) {
    const words = typed.dataset.words.split(',');
    let w = 0, c = 0, deleting = false;
    typed.textContent = '';
    function type() {
        const word = words[w];
        typed.textContent = word.slice(0, c);
        if (!deleting && c < word.length) { c++; setTimeout(type, 90); }
        else if (!deleting) { deleting = true; setTimeout(type, 1600); }
        else if (c > 0) { c--; setTimeout(type, 45); }
        else { deleting = false; w = (w + 1) % words.length; setTimeout(type, 300); }
    }
    type();
}

// ================= AI network background =================
const canvas = document.getElementById('hero-canvas');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (canvas && !reduceMotion) {
    const ctx = canvas.getContext('2d');
    let dots = [];
    const mouse = { x: null, y: null };

    function resize() {
        const ratio = window.devicePixelRatio || 1;
        canvas.width = canvas.offsetWidth * ratio;
        canvas.height = canvas.offsetHeight * ratio;
        ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
        const count = Math.min(90, Math.floor(canvas.offsetWidth * canvas.offsetHeight / 14000));
        dots = Array.from({ length: count }, () => ({
            x: Math.random() * canvas.offsetWidth,
            y: Math.random() * canvas.offsetHeight,
            vx: (Math.random() - 0.5) * 0.6,
            vy: (Math.random() - 0.5) * 0.6,
            r: Math.random() * 2 + 1,
        }));
    }

    function draw() {
        const w = canvas.offsetWidth, h = canvas.offsetHeight;
        ctx.clearRect(0, 0, w, h);
        for (const d of dots) {
            d.x += d.vx; d.y += d.vy;
            if (d.x < 0 || d.x > w) d.vx *= -1;
            if (d.y < 0 || d.y > h) d.vy *= -1;
            // Dots gently move away from the mouse
            if (mouse.x !== null) {
                const dx = d.x - mouse.x, dy = d.y - mouse.y, dist = Math.hypot(dx, dy);
                if (dist < 120) { d.x += dx / dist; d.y += dy / dist; }
            }
            ctx.beginPath();
            ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
            ctx.fillStyle = 'rgba(34, 211, 238, 0.7)';
            ctx.fill();
        }
        // Lines between nearby dots, like a neural network
        for (let i = 0; i < dots.length; i++) {
            for (let j = i + 1; j < dots.length; j++) {
                const a = dots[i], b = dots[j];
                const dist = Math.hypot(a.x - b.x, a.y - b.y);
                if (dist < 130) {
                    ctx.strokeStyle = `rgba(99, 102, 241, ${0.35 * (1 - dist / 130)})`;
                    ctx.lineWidth = 1;
                    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
                }
            }
        }
        requestAnimationFrame(draw);
    }

    const hero = canvas.parentElement;
    hero.addEventListener('mousemove', (e) => {
        const rect = canvas.getBoundingClientRect();
        mouse.x = e.clientX - rect.left; mouse.y = e.clientY - rect.top;
    });
    hero.addEventListener('mouseleave', () => { mouse.x = mouse.y = null; });
    window.addEventListener('resize', resize);
    resize();
    draw();
}